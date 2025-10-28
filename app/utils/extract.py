# import needed client instances from app
from app import get_client

# put base models and configs fin these pathes and import them as such:
from app.schema.models import *
from app.core.config import *
from app.utils.go import Chan
import logging
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.WARNING, 
    format="%(asctime)s - %(levelname)s - %(message)s",
)

async def extract(output_channel: Chan):
    """
    Extract phase: Reads data from a source (e.g., Elasticsearch, database, file) and sends items to the output channel.
    - Receives: Nothing. This is the start of the pipeline.
    - Emits: Dictionaries with raw data, e.g., {"text": str, "original_id": str, "source": str} to output_channel.
    - Manages: Progress updates; handle errors gracefully.
    NOTE: Customize data processing here, e.g., filter, combine fields. Skip certain items if needed (configurable).
    """
    try:
        # async loop, like async for:
            try:
                # Example: Connect to source (e.g., es_client = AsyncElasticsearch(...))
                # async for item in source_iterator(...):
                #     processed_item = {"text": ..., "original_id": ..., "source": ...}
                #     await output_channel.asend(processed_item)
                pass  # Replace with your extraction logic
            except Exception as e:
                pass  # Handle errors (add logging)
                # based on this logic, errors would not cause to run "finally" block
    finally:
        # output_channel.close()
        print("✅ Finished extraction.")
        