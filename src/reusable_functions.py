import pandas as pd
import numpy as np
from matplotlib.figure import Figure
from pathlib import Path

#Get the columns that needed for analysis
def get_columns (
        data:pd.DataFrame,
        column_names: list
) -> pd.DataFrame:
    
    """ Return a copy of the pandas data frame that has the columns specified in the list
    that is used as an argument in the function
    """
    new_df = data.copy()

    return new_df.loc[:,column_names]

#Make columns for analysis
def make_columns( 
        data: pd.DataFrame,
        column_name: str,
        column_value
        
) -> pd.DataFrame:

    """ Return a copy of the pandas data frame that has the new created column with it's assigned column values 
    """
    
    df_new = data.copy()

    df_new[column_name] = column_value

    return df_new

#Create a function to save figures:

def save_figure(
        figure_name: Figure,
        figure_filename: str,
        folder = "../../figures"
):
    """ Input a figure name, the filename of that figure, and then the designated figures folder to save a figure to that location
    """

    figure_path = Path(folder)/figure_filename

    figure_name.savefig(figure_path,
                        dpi=300,
                        bbox_inches= "tight")