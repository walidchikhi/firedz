#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FireDz 
------------------------------------------------------------------

``fireDz`` is a package for calculating fire risk indices (HDW, FWI) 
and visualizing fire weather forecasts, developed by Météo-Algérie.

********************************************************************************
"""
__all__ = []
__version__ = "1.0.0"
__license__ = 'CeCILL-C'
__authors__ = ['CHIKHI Walid', 'Kerroumi Nour Elisslam','HELALI MAHIDDINE ImadEddine']



class fireError(Exception):
    """Errors class for the package."""
    pass

from . import utils
from . import fireplot
from . import hdw
from . import fwi 
#from . import kbdi

