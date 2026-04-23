
import os
import chromadb
from chromadb.utils.data_loaders import ImageLoader
import utils

def main():
    
    model_type  = input(f"Enter model type for the collection to construct ({'/'.join(utils.MODEL_TYPES)}): ")
    if not model_type:
        model_type = 'OpenCLIP'

    # Get the list of image paths and IDs
    list_images_paths = [os.path.join(utils.SAMPLES_FOLDER, filepath) for filepath in os.listdir(utils.SAMPLES_FOLDER)]
    list_ids = [str(i) for i in list(range(len(list_images_paths)))]

    # Initialize the ChromaDB client
    chroma_client = chromadb.PersistentClient(path="./chroma_db")

    # Load the image data loader
    data_loader = ImageLoader()

    # Get the embedding function based on the model type
    embedding_function = utils.get_embedding_function(model_type)

    print("Creating collection...")
    collection = chroma_client.create_collection(
        name='multimodal_collection_' + model_type,
        embedding_function=embedding_function,
        data_loader=data_loader,

    )

    print("Adding images to collection...")
    collection.add(
        ids=list_ids,
        uris=list_images_paths,
    )


if __name__ == "__main__":
    main()  # Change to 'OpenAI' if needed