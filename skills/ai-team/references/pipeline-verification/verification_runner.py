"""Run ML pipeline verification stages and persist their results."""

import json
import math
from pathlib import Path
import time
import traceback


TRAINING_EPOCHS = 5
STAGES = (
    ('training', None),
    ('evaluation', 'training'),
    ('selection', 'evaluation'),
    ('analysis', 'selection'),
    ('inference', 'selection'),
)
OPTIONAL_CHECKS = (
    ('data_registry', None),
    ('model_registry', 'inference'),
)


def plot_loss(path, training_loss, *, validation_loss=None, best_epoch=None, title='Training history'):
    """Save and read back a PNG built from the actual epoch history."""
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure
    from matplotlib.image import imread

    series = [('Training loss', training_loss, 'o')]
    if validation_loss is not None:
        series.append(('Validation loss', validation_loss, 's'))
    figure = Figure(figsize=(7, 4), dpi=150, tight_layout=True)
    FigureCanvasAgg(figure)
    axes = figure.subplots()
    epochs = list(range(1, TRAINING_EPOCHS + 1))
    for label, values, marker in series:
        if len(values) != TRAINING_EPOCHS or not all(math.isfinite(value) for value in values):
            raise ValueError(f'{label} must have {TRAINING_EPOCHS} finite epoch values')
        axes.plot(epochs, values, marker=marker, label=label)
    if best_epoch is not None:
        if best_epoch not in epochs:
            raise ValueError('Best checkpoint epoch is outside the training history')
        axes.axvline(best_epoch, color='gray', linestyle='--',
                     label=f'Best checkpoint (epoch {best_epoch})')
    axes.set(title=title, xlabel='Epoch', ylabel='Loss', xticks=epochs)
    axes.grid(axis='y', alpha=0.3)
    axes.legend()
    figure.savefig(path, format='png')
    if not imread(path, format='png').size:
        raise ValueError('Could not read the saved training loss graph')


def run(workflow, output, *, optional=()):
    """Run the five core stages and any explicitly selected registry checks."""
    enabled = set(optional)
    unknown = enabled - {name for name, _ in OPTIONAL_CHECKS}
    if unknown:
        raise ValueError(f'Unknown optional checks: {sorted(unknown)}')
    stages = STAGES
    if 'data_registry' in enabled:
        stages = (('restore_dataset', None), ('training', 'restore_dataset'), STAGES[1],
                  ('data_registry', 'evaluation')) + STAGES[2:]
    if 'model_registry' in enabled:
        stages += (('model_registry', 'inference'),)
    output = Path(output).resolve()
    output.mkdir(mode=0o700, parents=True, exist_ok=False)
    results = {}
    counts = dict(passed=0, failed=0, blocked=0)
    for stage, prerequisite in stages:
        start = time.monotonic()
        if prerequisite and results[prerequisite]['status'] != 'passed':
            result = dict(status='blocked', reason=f'{prerequisite} did not pass')
        else:
            print(f'RUN     {stage}', flush=True)
            try:
                evidence = getattr(workflow, stage)()
                if not isinstance(evidence, dict) or not evidence:
                    raise ValueError('Stage must return a nonempty evidence dictionary')
                if stage == 'training':
                    if evidence.get('epochs') != TRAINING_EPOCHS:
                        raise ValueError(f'Expected {TRAINING_EPOCHS} completed epochs')
                    graph = (output / evidence['loss_graph']).resolve()
                    if output not in graph.parents or not graph.is_file() or graph.stat().st_size == 0:
                        raise ValueError('Training loss graph is missing from the run directory')
                json.dumps(evidence, allow_nan=False)
                result = {**evidence, 'status': 'passed'}
            except Exception as error:
                result = dict(status='failed', reason=str(error), traceback=traceback.format_exc())
                traceback.print_exc()
        status = result['status']
        results[stage] = {**result, 'stage': stage, 'seconds': round(time.monotonic() - start, 2)}
        counts[status] += 1
        overall = 'failed' if counts['failed'] else 'passed' if len(results) == len(stages) else 'running'
        pending = output / 'verification.json.tmp'
        pending.write_text(json.dumps(dict(status=overall, stages=list(results.values())),
                                      indent=2, allow_nan=False))
        pending.replace(output / 'verification.json')
        print(f'{status.upper():7} {stage}', flush=True)
    print(', '.join(f'{count} {status}' for status, count in counts.items()), flush=True)
    return 0 if counts['passed'] == len(stages) else 1
