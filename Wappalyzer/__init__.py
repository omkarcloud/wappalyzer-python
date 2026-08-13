"""
Welcome to ``wappalyzer-python3`` API documentation!

:see: `Wappalyzer` and `WebPage`.
"""

from .Wappalyzer import Wappalyzer, analyze
from .webpage import WebPage
__all__ = ["Wappalyzer", 
           "WebPage", 
           "analyze"]
