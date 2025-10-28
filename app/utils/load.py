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

async def load(input_channel: Chan, done_channel: Chan):
    """
    Load phase: Inserts transformed data into the target (e.g., Qdrant, database).
    - Buffers items for efficient batch inserts.
    - Signals completion via done_channel.
    """
    batch = []  # List to hold items for batching
    next_id = 1  # Or your ID generation logic

    try:
        # async loop, like async for:
        async for item in input_channel:
            try:
        
            # Prepare item for insertion, e.g.:
            # buffer.append(YourStruct(id=next_id, data=item["data"], ...))
                next_id += 1
                if len(batch) >= BATCH_SIZE:  # Define BATCH_SIZE, e.g., 100
                    # await target.upsert(...)  # Or your insert method
                    batch.clear()
            except Exception as e:
                pass  # Handle errors (add logging)
                # based on this logic, errors would not cause to run "finally" block
        if batch:
            # sending what left
            # await target.upsert(...)
            pass
    finally:
        print("✅ Finished loading.")

