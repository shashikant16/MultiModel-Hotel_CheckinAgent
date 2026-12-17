import os
import glob
import traceback
from dotenv import load_dotenv

from openai import OpenAI
from azure.identity import DefaultAzureCredential
from azure.identity import get_bearer_token_provider


def main():

    # Clear console
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        # Load configuration
        load_dotenv()

        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")

        print("Endpoint:", azure_openai_endpoint)
        print("Deployment:", model_deployment)

        # Initialize OpenAI client
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(),
            "https://ai.azure.com/.default"
        )

        openai_client = OpenAI(
            base_url=azure_openai_endpoint,
            api_key=token_provider
        )

        # Create vector store
        print("\nCreating vector store...")

        vector_store = openai_client.vector_stores.create(
            name="travel-brochures"
        )

        # Load brochures
        file_streams = [
            open(f, "rb")
            for f in glob.glob("brochures/*.pdf")
        ]

        if not file_streams:
            print("No PDF files found in brochures folder!")
            return

        # Upload PDFs
        file_batch = (
            openai_client.vector_stores.file_batches.upload_and_poll(
                vector_store_id=vector_store.id,
                files=file_streams
            )
        )

        for f in file_streams:
            f.close()

        print(
            f"Uploaded {file_batch.file_counts.completed} files"
        )

        # Maintain conversation context
        last_response_id = None

        while True:

            input_text = input(
                '\nEnter a question (or type "quit" to exit): '
            )

            if input_text.lower() == "quit":
                print("Goodbye!")
                break

            if not input_text.strip():
                print("Please enter a question.")
                continue

            try:

                print("\nCalling model...")

                response = openai_client.responses.create(
                    model=model_deployment,
                    instructions="""
                    You are a travel assistant that provides information
                    on travel services available from Margie's Travel.

                    Answer questions using the travel brochures.

                    Search the web for current information about
                    destinations and travel advice.
                    """,
                    input=input_text,
                    previous_response_id=last_response_id,
                    tools=[
                        {
                            "type": "file_search",
                            "vector_store_ids": [vector_store.id]
                        },
                        {
                            "type": "web_search"
                        }
                    ]
                )

                print("\nResponse:\n")
                print(response.output_text)

                last_response_id = response.id

            except Exception:

                print("\nREQUEST ERROR")
                traceback.print_exc()

    except Exception:

        print("\nSTARTUP ERROR")
        traceback.print_exc()


if __name__ == "__main__":
    main()