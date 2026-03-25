import pandas as pd
import matplotlib.pyplot as plt

global file_content
file_content=pd.DataFrame()


def take_csv(filename):
    df_csv=pd.read_csv(filename)
    file_content=df_csv
    return file_content


def pivot_tables(index_name,pivot_index,aggrefunc):
    df=file_content
    df_pivot= pd.pivot_table(
        df,
        values=pivot_index,
        index=index_name,
        sort=True,
        aggfunc=aggrefunc
    )

    return df_pivot


def chart_maker(x_content,y_content):
    x = [colm for _, colm in list(file_content[x_content])]
    y = [colm for _, colm in list(file_content[y_content])]

    fig=plt.figure(figsize=(5,4))
    
    # Line Graph:
    ax=fig.add_subplot(111)
    ax.plot(x, y)
    ax.set_title("Line Chart")
    ax.set_xlabel(x_content)
    ax.set_ylabel(y_content)
    
    
    # bar graph:
    bx= fig.add_subplot(111)
    bx.bar(x,y)
    bx.set_title("Bar Chart")
    bx.set_xlabel(x_content)
    bx.set_ylabel(y_content)

    # Scatter graph
    sx= fig.add_subplot(111)
    sx.scatter(x,y)
    sx.set_title("Bar Chart")
    sx.set_xlabel(x_content)
    sx.set_ylabel(y_content)

    # Pie Chart:
    px= fig.add_subplot(111)
    px.pie(x,labels=x_content,autopct="%1.1f%%",radius=2)
    px.pie(y,labels=y_content,autopct="%1.1f%%",radius=2)
    sx.set_title("Pie Charts")

    # histogram :
    hx= fig.add_subplot(111)
    hx.hist(x,bin=5,density=True,label=x_content)
    hx.hist(y,bin=5,density=True,label=y_content)
    hx.set_title("Histogram chart")



    





    

