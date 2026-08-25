import getpass

from destinelab import AuthHandler
import json

from dotenv import load_dotenv
import os

load_dotenv()  # loads .env into environment


if __name__ == "__main__":

    print(
        "This script demonstrates how to retrieve information from your Destine Platform account token."
    )
    print(
        "To request 'restricted' access for Destine Data Lake resources, you will need to provide the sub claim in the token."
    )

    # Get username from env or prompt
    username = os.getenv("DESP_USERNAME")
    if not username:
        username = input("Enter your Destine username: ").strip()

    # Get password from env or prompt (masked)
    password = os.getenv("DESP_PASSWORD")
    if not password:
        password = getpass.getpass("Enter your Destine password: ").strip()

    if not username or not password:
        raise ValueError(
            "DESP_USERNAME and DESP_PASSWORD must be provided either in the .env file or via user input."
        )

    # ------------------------------------------------------
    # START OF DEMONSTRATION
    # ------------------------------------------------------

    handler = AuthHandler(username, password)
    dedl_access_token = handler.get_token()

    # Demonstrate get_decoded_token utility method on the handler, which can be used outside of the main flow to decode any token (e.g. for debugging or inspection purposes)
    decoded_desp_access_token = handler.get_decoded_token(handler.desp_access_token)
    decoded_dedl_access_token = handler.get_decoded_token(dedl_access_token)

    print("\n\n------------------------------------------------------\n\n")

    # Print the decoded token in a pretty JSON format, send this to Destination Earth Data Lake Support who will then be able to give you 'restricted' access
    print(
        f"Decoded DESP access token using AuthHandler utility method: {json.dumps(decoded_desp_access_token, indent=2, sort_keys=True)}"
    )

    print("\n\n------------------------------------------------------\n\n")

    print(
        f"Decoded DEDL access token using AuthHandler utility method: {json.dumps(decoded_dedl_access_token, indent=2, sort_keys=True)}"
    )

    # ------------------------------------------------------
    # END OF DEMONSTRATION
    # ------------------------------------------------------
