import os
import chromadb
from chromadb.utils.data_loaders import ImageLoader
import utils

def main():
    model_type  = input(f"Enter model type ({'/'.join(utils.MODEL_TYPES)}): ")
    if not model_type:
        model_type = 'OpenCLIP'
    
    image_query  = input(f"Enter path of the image : ")
    if not image_query:
        image_query = 'image_query.png'
            
    data_loader = ImageLoader()
    chroma_client = chromadb.PersistentClient(path="./chroma_db") 

    print("Loading existing collection...")
    collection = chroma_client.get_collection(
        name="multimodal_collection_"+model_type,
        data_loader=data_loader)


    print("Querying collection...")
    results = collection.query(
        query_uris=[os.path.join(utils.PARENT_FOLDER, image_query)],
        include=['uris', 'distances'],
        n_results=3

    )
    for i in range(3):
        print(f"Result {i+1}:")
        print(f"URI: {results['uris'][0][i]}")
        print(f"Distance: {results['distances'][0][i]}")
        print()
    print("Done.")


if __name__ == "__main__":
    main() 