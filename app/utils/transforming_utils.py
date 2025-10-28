from app import get_deduper, get_es_client, get_pytriton
from app.schema.models import QARecord
from app.core.config import (
    EMBEDDING_KEY,
    READING_INDEX_NAME,
)
import numpy as np
from app.utils.go import Chan
import logging
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.WARNING, 
    format="%(asctime)s - %(levelname)s - %(message)s",
)



async def transform(input_channel: Chan, output_channel: Chan):
    """
    Transform phase: Processes items (e.g., chunking, embedding) and sends transformed data to output_channel.
    Handles batching or complex ops; can be split into multiple functions (e.g., chunker + embedder) if needed.
    """
    try:
        # Example: Initialize clients (e.g., model clients for embedding)
        async for item in input_channel:
            try:
                # Process item, e.g.:
                # - Chunk text if too long
                # - Compute embeddings or other transformations
                # transformed_item = {"vector": ..., "payload": {...}}
                # await output_channel.asend(transformed_item)
                pass  # Replace with your transformation logic
            except Exception as e:
                pass  # Handle errors (add logging)
                # based on this logic, errors would not cause to run "finally" block
    finally:
        output_channel.close()