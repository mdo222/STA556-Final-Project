import pandas as pd
import numpy as np

#Get the columns that needed for analysis
def get_columns (
        data:pd.DataFrame,
        column_names: list
) -> pd.DataFrame:
    
    """ Return a copy of the pandas data frame that has the columns specifies in the list
    that is used as an argument in the function
    """

    return data.loc[:,column_names].copy()

#