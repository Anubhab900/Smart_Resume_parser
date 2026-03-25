import streamlit as st
import yfinance as yf
import plotly.express as px
import plotly.graph_objects as go


st.title("Stock Exchange Dashboard")

ticker_choices = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Google": "GOOG"
}

ticker_period = ["1d","5d","1mo","3mo","6mo","1y","5y","max"]

# Dropdown selection
input_ticker = st.selectbox("Select Company", list(ticker_choices.keys()),width="stretch")
input_hist_prd = st.selectbox("Select History Period", ticker_period,width="stretch")

input_SMA_Window = st.number_input("Enter SMA window size here", min_value=1,width="stretch")
input_EMA_Window = st.number_input("Enter EMA window size here", min_value=1,width="stretch")
input_RSI_Window = st.number_input("Enter RSI window size here", min_value=1,width="stretch")

global hist_data

ticker_obj = yf.Ticker(ticker_choices[input_ticker])
hist_data = ticker_obj.history(period=input_hist_prd)

if st.button("Show Details"):

    with st.expander("View Raw Data"):
      st.write(hist_data)
    
    SMA=hist_data['Close'].rolling(window=input_SMA_Window if input_SMA_Window else 0).mean().astype(float)
    EMA=hist_data['Close'].ewm(span=input_EMA_Window if input_EMA_Window else 1).mean().astype(float)
    
    # RSI
    delta = hist_data["Close"].diff()

    gain = (delta.where(delta > 0, 0)).rolling(window=input_RSI_Window).mean().astype(float)
    loss = (-delta.where(delta < 0, 0)).rolling(window=input_RSI_Window).mean().astype(float)

    rs = gain / loss
    RSI = 100 - (100 / (1 + rs))

    if len(RSI.dropna()) > 1:
       rsi_delta = RSI.iloc[-1] - RSI.iloc[-2]
    else:
       rsi_delta = 0
    
    col1,col2,col3 = st.columns(3)
    
    with col1:
        st.metric("SMA",round(SMA.iloc[-1],2))

    with col2:
        st.metric("EMA",round(EMA.iloc[-1],2))

    with col3:
        st.metric("RSI",round(RSI.iloc[-1],2),round(rsi_delta,2),delta_color="normal",border=True)        

    # Plot chart
    fig = px.line(hist_data, y="Close", title="Stock Price")
    st.plotly_chart(fig)

    fig_1=go.Figure(data=[go.Candlestick(x=hist_data.index,
                open=hist_data['Open'],
                high=hist_data['High'],
                low=hist_data['Low'],
                close=hist_data['Close'])])
    st.plotly_chart(fig_1)

if st.button("Summary"):
   #hist_data=temp_data
   start_price = hist_data['Close'].iloc[0]
   end_price = hist_data['Close'].iloc[-1]
   
   csv = hist_data.to_csv().encode('utf-8')
   price_change = end_price - start_price
   percent_change = (price_change / start_price) * 100

   highest_price = hist_data['High'].max()
   lowest_price = hist_data['Low'].min()
   avg_volume = hist_data['Volume'].mean()

   st.subheader("Performance Summary")

   col1, col2, col3 = st.columns(3)

   col1.metric("Start Price", f"${start_price:.2f}")
   col2.metric("End Price", f"${end_price:.2f}")
   col3.metric("Change", f"${price_change:.2f}", f"{percent_change:.2f}%")

   col4, col5 = st.columns(2)

   col4.metric("Highest Price", f"${highest_price:.2f}")
   col5.metric("Lowest Price", f"${lowest_price:.2f}")

   st.write("Average Volume:", int(avg_volume))

   st.download_button(
    label="Download CSV",
    data=csv,
    file_name="stock_data.csv",
    mime="text/csv"
)         



   