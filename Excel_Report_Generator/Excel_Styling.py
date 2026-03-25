import openpyxl as op
import pandas as pd
from Logic import file_content
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill, Alignment, Border, Side

# Creating a workbook
wb= Workbook()
ws= wb.active

data=pd.DataFrame()

# title------
def title(title_name):
    ws.title=title_name

def Accept_Data():
    data=file_content
    return data

## For writing data into the workbook.
def Write_Data():
    for row in data:
        ws.append(row)

def Header_Styling(bold_input , color_input , start_color , end_color , fill_type_input , alignment_input):
    header_font= Font(bold=bold_input, color=color_input )  
    header_fill = PatternFill(start_color= start_color, end_color= end_color, fill_type= fill_type_input)
    alignment = Alignment(horizontal= alignment_input)     

    for cell in ws[1]:
        cell.font= header_font
        cell.fill= header_fill
        cell.alignment=alignment


def Border_Styling(side_style_input, column_name_dict ):

    side_style=Side(style=side_style_input)
    border_style = Border(left=side_style, right=side_style, top=side_style, bottom=side_style)

    for row in ws.iter_rows():
        for cell in row:
            cell.border=border_style
    
    # column_name_dict for column selecction and width adjusting....
    for colm in list(column_name_dict.keys()):
        ws.column_dimensions[colm].width= column_name_dict[colm] 

def Save_Excel_File(Save_file_name):
    filename= Save_file_name + ".xlxs"
    wb.save(filename)











