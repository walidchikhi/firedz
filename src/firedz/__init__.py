#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FireDz 
------------------------------------------------------------------

``fireDz`` is a package of classes, designed to handle calculate fire risk using multiple index,
developed by Météo-Algérie.

********************************************************************************
"""
__all__ = []
__version__ = "1.0.0"
__license__ = 'CeCILL-C'
__authors__ = ['Kerroumi Nour Elisslam']



class fireError(Exception):
    """Errors class for the package."""
    pass

from . import fetchdata
from . import utils
from . import fireplot
from . import hdw
from . import fwi 
#from . import kbdi
