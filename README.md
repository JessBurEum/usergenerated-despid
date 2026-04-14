# UserGenerated DESP ID

- This project demonstrates how to retrieve the DESP ID (sub claim of desp token) of a destine platform user using the destinelab python library
- If your support coordinator has approved you for 'restricted' access to Destine Data Lake resources, you will need to provide your DESP ID when requesting access to those resources. This project will show you how to retrieve your DESP ID using the destinelab library and your Destine Platform credentials.


## Version 1.14

### Installation

To install the destinelab library, you can use pip (with or without uv):
- Python version 3.8 or higher is required.

```bash 

# This works with pip 
pip install destinelab==1.14


# with uv we need to specify the index strategy to avoid uv trying to find the package in the main pypi index first and failing
uv pip install destinelab==1.14


```

then

```bash

# To handle credentials in a secure way, we can use the python-dotenv library to load them from a .env file. Install it with pip:
uv pip install python-dotenv

```

alternatively the following should work using the requirements.txt file included in this repo:

```bash

# PIP: or using requirements.txt file
pip install -r requirements.txt

# PIP: or to upgrade if you already have the dependencies installed
pip install -r requirements.txt --upgrade

# UV: or using requirements.txt file
uv pip install -r requirements.txt

# UV: or to upgrade if you already have the dependencies installed
uv pip install -r requirements.txt --upgrade


```


### getting the DESP ID of a user

- See demo_script.py for an example of how to retrieve the DESP ID (sub claim in the token) of a destine platform user using the destinelab library. The DESP ID is required to request 'restricted' access for Destine Data Lake resources.
- The script loads the user's credentials from a .env file, retrieves the access token from the Destine Platform, and decodes it to extract the sub claim (DESP ID).
    - Rename the .env.example file to .env and add your Destine Platform credentials (DESP_USERNAME and DESP_PASSWORD) before running the script.
- If .env file is not used, the script will prompt the user to input their credentials securely via the command line.


```python

import getpass

from destinelab import AuthHandler
import json

from dotenv import load_dotenv
import os

load_dotenv()  # loads .env into environment

# Get username from env or prompt
username = os.getenv("DESP_USERNAME")
if not username:
    username = input("Enter your Destine username: ").strip()

# Get password from env or prompt (masked)
password = os.getenv("DESP_PASSWORD")
if not password:
    password = getpass.getpass("Enter your Destine password: ").strip()

handler = AuthHandler(username, password)
dedl_access_token = handler.get_token()

# This will decode the desp access token (token from Destine Platform) and return the payload, which contains the sub claim (DESP ID that we need to request 'restricted' access)
decoded_desp_access_token = handler.get_decoded_token(handler.desp_access_token)

```