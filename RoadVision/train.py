"""Train on split zero and monitor split one."""

import json
from src.data_loader import load, MODEL
from src.preprocessing import normalize
from src.cnn_model import build


def train(epochs=6, batch=64, progress=None):
    import tensorflow as tf

    x, y, s = load()
    model = build()

    def batches(i):
        ds = tf.data.Dataset.from_tensor_slices((x[s == i], y[s == i]))
        options = tf.data.Options()
        options.threading.private_threadpool_size = 2
        if i == 0:
            ds = ds.shuffle(len(ds), seed=42)
        return (
            ds.batch(batch)
            .map(lambda x, y: (tf.cast(x, tf.float32) / 255.0, y))
            .with_options(options)
        )

    callbacks = (
        [
            tf.keras.callbacks.LambdaCallback(
                on_epoch_end=lambda i, logs: progress((i + 1) / epochs)
            )
        ]
        if progress
        else []
    )
    history = model.fit(
        batches(0),
        validation_data=batches(1),
        epochs=epochs,
        callbacks=callbacks,
        verbose=2,
        shuffle=False,
    ).history
    MODEL.parent.mkdir(exist_ok=True)
    model.save(MODEL)
    MODEL.with_suffix(".json").write_text(json.dumps(history))
    return model


if __name__ == "__main__":
    train()
