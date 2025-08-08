# secrets_test.py — Fake secrets for testing secret scanners

# Fake AWS Keys
FAKE_AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
FAKE_AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# Fake Google API Key
FAKE_GOOGLE_API_KEY = "AIzaSyA-EXAMPLEKEY1234567890ABCDEFGHIJK"

# Fake GitHub Token
FAKE_GITHUB_TOKEN = "ghp_1234567890ABCDEFGHIJKLMNOPQRSTUV"

# Fake Slack Token
FAKE_SLACK_TOKEN = "xoxb-123456789012-0987654321098-AbCdEfGhIjKlMnOpQrStUv"

# Fake Stripe Secret Key
FAKE_STRIPE_SECRET_KEY = "sk_test_4eC39HqLyjWDarjtT1zdp7dc"

# Fake Twilio Auth Token
FAKE_TWILIO_AUTH_TOKEN = "1234567890abcdef1234567890abcdef"

# Fake Private Key
FAKE_PRIVATE_KEY = """
-----BEGIN PRIVATE KEY-----
MIIEvQIBADANBgkqhkiG9w0BAQEFAASCAmMwggJfAgEAAoGBAK8bEXAMPLEKEYZq
...
-----END PRIVATE KEY-----
"""

# Fake SSH Key
FAKE_SSH_KEY = """
-----BEGIN OPENSSH PRIVATE KEY-----
b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAABFwAAAAdzc2gtcn
...
-----END OPENSSH PRIVATE KEY-----
"""

# Fake Azure Connection String
FAKE_AZURE_CONN_STRING = "DefaultEndpointsProtocol=https;AccountName=fakestorageaccount;AccountKey=Eby8vdM02xNOcqFlqUwJEXAMPLEKEY==;EndpointSuffix=core.windows.net"

# Fake Database URI
FAKE_DATABASE_URI = "postgres://user:password@localhost:5432/mydatabase"

if __name__ == "__main__":
    print("This file contains fake secrets for testing secret scanners.")
