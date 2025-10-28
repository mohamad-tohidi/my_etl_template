from app.utils.extract import extract
from app.utils.load import load
from app.utils.transforming_utils import transform
from go import go, chan, run

async def main():
    """
    Coordinator: Sets up channels, clients, and runs the ETL pipeline concurrently.
    - Customize channel sizes, worker counts, and configs.
    - Setup target (e.g., create collection if needed).
    """

    # Channels for pipeline stages
    extract_ch = chan(maxsize=10_000, name="extracted")
    transform_ch = chan(10_000, name="transformed")
    done_ch = chan()  # For completion signal
    # Optional: Initialize progress bars
    # extract_ch.init_progress(position=0)
    # transform_ch.init_progress(position=1)
    try:

        # Setup target if needed, e.g.:
        # if await target.collection_exists(...):
        #     await target.delete_collection(...)
        # await target.create_collection(...)

        print("\nStarting ETL pipeline...")

        # Run extract (single worker usually sufficient)
        go(extract, source_config={}, output_channel=extract_ch)

        # Run transform (scale with multiple workers)
        for _ in range(5):  # Adjust based on compute needs
            go(transform, extract_ch, transform_ch)

        # Run load (single worker)
        go(load, target_config={}, input_channel=transform_ch, done_channel=done_ch)

        # Wait for completion signal
        async for final_message in done_ch:
            print(f"\n✅ ETL finished: {final_message}")
            break
    finally:
        print("\n🚀 Pipeline complete.")
        extract_ch.close()
        transform_ch.close()
        done_ch.close()


if __name__ == "__main__":
    run(main)
