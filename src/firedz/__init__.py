#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FireDz 
------------------------------------------------------------------

``fireDz`` is a package of classes, designed to handle calculate fire risk using multiple index,
developed by Météo-Algérie.

********************************************************************************
"""
import os
import subprocess
import os
import numpy 
import pandas 
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from functools import reduce
from mpl_toolkits.basemap import Basemap

# some extra informations

__all__ = []
__version__ = "1.0.0"
__license__ = 'CeCILL-C'
__authors__ = ['Walid CHIKHI', 'Helali ','Kerroumi']



class fireError(Exception):
    """Errors class for the package."""
    pass

from . import fetchdata
from . import fireplot
from . import hdw 
from . import kbdi
from . import fwi
from . import config
from . import utils





def firerisk(self, df, variable):
    """
    Calculate fire risk based on the given variable.
    """
    if variable == 'HDW':
        return hdw.hdw(df)
    elif variable == 'KBDI':
        return kbdi.kbdi(df)
    elif variable == 'FWI':
        return fwi.fwi(df)
    else:
        raise ValueError("Unknown fire risk variable")