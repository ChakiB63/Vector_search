
import os
from chromadb.utils.embedding_functions import OpenCLIPEmbeddingFunction
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction


PARENT_FOLDER = os.path.dirname(os.path.abspath(__file__))

# Define the folder where sample images are stored
SAMPLES_FOLDER = os.path.join(PARENT_FOLDER, "samples")

# Define the model types available
MODEL_TYPES = ['OpenCLIP', 'OpenAI', 
                ]  # Add more models as needed

def get_embedding_function(model_type):
    if model_type == 'OpenCLIP':
        return OpenCLIPEmbeddingFunction()
    
    elif model_type == 'OpenAI':
        return OpenAIEmbeddingFunction(
            model_name="text-embedding-3-small", 
            api_key_env_var="OPENAI_API_KEY"
        )
    
    # Example for another model
    # Make sure to install the required packages to it set up
    # Use the same pattern as above
    # elif model_type == 'AnotherModel':
    #     return AnotherModelEmbeddingFunction()


    else:
        raise ValueError("Unsupported model type. Choose 'OpenCLIP' or 'OpenAI'.")
    