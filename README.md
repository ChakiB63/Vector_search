# Project Documentation

## Overview

This documentation provides a comprehensive guide for setting up and using the project, which involves generating a collection of image embeddings and querying for similar images. The project utilizes various models for embedding and is structured to facilitate easy integration and usage.

## Project Setup

### 1. Environment Setup

To set up the project environment and install all required dependencies, follow these steps:

- **Run the Setup Script**: Execute the following command in your terminal or command prompt:

```bash
setup_poetry.bat
```

This script will configure the project environment.

Then add this in the file created pyproject.toml:
dependencies = [
    "chromadb (>=1.0.15,<2.0.0)",
    "pillow (>=11.3.0,<12.0.0)",
    "open-clip-torch (>=3.1.0,<4.0.0)"
]

Then run these 2 commands:
```poetry install``` To install dependencies

```poetry env activate``` To activate the Poetry environment


### 2. Model Configuration

After setting up the environment, you need to configure the model for generating the collection. This involves:

- **Adding the Model**: Update the `utils` module to include the model you wish to use for generating embeddings. Ensure that the model is compatible with the embedding function you plan to utilize.

- **Model Types**: Add your model type (model name) to the list of model types that you want to use in your project. This list will guide the selection of the appropriate embedding function during the collection generation process.

## Collection Construction

### 3. Running the Collection Constructor

To construct the collection of image embeddings, execute the following script:

```bash
python db_constructor.py
```

This script will create a collection based on the specified embedding function and the models defined in the `utils` module. Ensure that all images are properly loaded and accessible for embedding.

## Querying the Collection

### 4. Running the Query Script

To query the collection and retrieve the top 3 most similar images to a specified query image, run the following command:

```bash
python main.py
```

This script will process the query image and return the three images from the collection that are most similar, based on the embedding comparisons.

## Conclusion

This documentation outlines the essential steps for setting up the project, configuring models, constructing the collection, and querying for similar images. By following these instructions, you will be able to effectively utilize the project for image embedding and similarity search tasks. For further assistance or troubleshooting, please refer to the project's source code or reach out to the development team.