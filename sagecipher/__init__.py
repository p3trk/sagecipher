from importlib.metadata import version

from sagecipher.cipher import Cipher, SshAgentKeyError

__version__ = version("sagecipher")

__all__ = ["Cipher", "SshAgentKeyError", "__version__"]
