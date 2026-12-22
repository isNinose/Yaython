"""Use synthetic credentials for the local mock servers."""
import os

os.environ["YAYTHON_API_KEY"] = "test-app-key"
os.environ["YAYTHON_WEB_API_KEY"] = "test-web-key"
os.environ["YAYTHON_API_VERSION_KEY"] = "test-version-key"
os.environ["YAYTHON_SIGNED_INFO_SHARED_KEY"] = "test-shared-key"
