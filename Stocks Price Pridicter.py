import tkinter as tk

import mysql.connector as mc
cn = mc.connect(
    host="localhost",
    user="root",
    password="2006",
    database="stockmain"
)
#-------------------------------------------------------------------------------------

def indata():
    cursor = cn.cursor() 
    q1 = en1.get()
    q2 = en2.get()
    q3 = en3.get()
    print(q3)
    
    query = "INSERT INTO userdata (name, password) VALUES (%s, %s)"
    values = (q1, q2)
    
    asb = "INSERT INTO ticker (ticker) VALUES (%s)"
    val2 = (q3,)
    
    cursor.execute(query, values)
    cursor.execute(asb, val2)
    cn.commit()
    
    print("Data inserted successfully!")
    cursor.close()
    cn.close()

    #---------------------------------------------------------------------------------

def nextPage():
    import requests
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    import pandas_datareader as data
    import mysql.connector as mcb
    import tkinter as tk
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    from matplotlib.figure import Figure

    window = tk.Tk()
    window.title("Stock Analysis")


    cn2 = mcb.connect(
        host="localhost",
        user="root",
        password="2006",
        database="stockmain"
    )
    cr1=cn2.cursor()
    cr1.execute("SELECT * FROM ticker ORDER BY id DESC LIMIT 1")
    res4 = cr1.fetchone()
    print(res4)

    # Alpha Vantage API key
    api_key = "XSQS2QJYHICY1VQ7"
    symbol=res4[0]
    interval="5min"

    # Function to fetch intraday stock data from Alpha Vantage
    def intra(symbol, interval):
        url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval={interval}&apikey={api_key}"
        res = requests.get(url)
        data = res.json()
        return data

    print(intra(symbol,interval))


    # Fetch intraday market data for Apple (interval of 1 minute)
    data1 = intra(symbol, "1min")

    # Extract the closing prices
    time_series = data1["Time Series (1min)"]

    #----------------------------------ARRANGEMENT OF GRAPHS------------------------------------------------

    fig = Figure(figsize=(20, 35), dpi=100)
    gs = fig.add_gridspec(2, 2)


    #---------------------------------------------------------------------------------------

    closing_prices = pd.Series([float(data["4. close"]) for data in time_series.values()])
    volume=[int(data["5. volume"]) for data in time_series.values()]
    low=pd.Series([float(data["3. low"]) for data in time_series.values()])
    high=pd.Series([float(data["2. high"]) for data in time_series.values()])

    #--------------------------------------MOVING AVERAGE OF 10 AND 40 MINUTES------------------------------------------------------------

    def calculate_moving_average(data, window):
        return data.rolling(window=window).mean()

    win1=10
    p1=calculate_moving_average(closing_prices,win1)

    def calculate_moving(data, window):
        return data.rolling(window=window).mean()

    win2=40
    p2=calculate_moving(closing_prices,win2)

    #----------------------------------------ANALYZE THE MOVING AVERAGE DATA------------------------------------------------

    def analy(stock_prices):

        ten = sum(stock_prices[-10:]) / 10
        forty = sum(stock_prices[-40:]) / 40

        if ten > forty:
            return "Stock is going up."
        elif ten< forty:
            return "Stock is going down."
        else:
            return "Stock is relatively stable."

    
    result1 = analy(closing_prices)
    print(result1)

    #-----------------------------------------RSI INDICATOR --------------------------------------------------------

    l9=[]
    l12=[]
    first = closing_prices[0:100]
    for i in first:
        l9.append(round(i,2))

    sublists = [l9[i:i+10] for i in range(0, 100, 10)]

    # Print the sublists
    for sublist in sublists:
        sp=sublist

        l1=[]
        l2=[]

        for i in range(1, len(sp)):
            if sp[i]>sp[i-1]:
                c=sp[i]-sp[i-1]
                l1.append(c)
            else:
                d=sp[i-1]-sp[i]
                l2.append(d)

        cx=0
        for i in l1:
            cx=cx+i
        x1=cx/9

        dx=0
        for j in l2:
            dx=dx+j
        x2=dx/9

        rs=(x1/x2)

        rsi=round((100-(100/(1+rs))),2)
        l12.append(rsi)


    z=0
    for k in l12:
        z=z+k
        f1=z/len(l12)


    #-------------------------------------------AI OF RSI INDICATOR-------------------------------------------

    def predict(rsi):
        if rsi > 72:
            return "Down"  
        elif rsi >50 and rsi< 60:
            return "High chance of go UP"
        elif rsi <50 and rsi >40:
            return "High chance of go DOWN"
        elif rsi < 28:
            return "Up" 
        else:
            return "Uncertain"  

    ab=round(f1,2)
    aqw=predict(ab)
    print(aqw)

    #-------------------------------------Avreage price--------------------------------------


    def ca2(high, low, close, volume):
        tp1 = (high + low + close) / 3
        cp1= np.cumsum(tp1* volume)
        cv1 = np.cumsum(volume)
        vwap = cp1 / cv1
        return vwap

    vwap = ca2(low,high,closing_prices,volume)

    zx=[]
    for i in vwap:
        zx.append(i)
    zx1=len(zx)
    kp=0
    for j in zx:
        kp=kp+j
    zx2=kp/zx1
    print("Average price ",zx2)

    #------------------------------------------AVERAGE AND AI OF VOLUME INDICATOR-------------------------------------


    def avgv(volume, p):
        return np.mean(volume[-p:])

    def anav(cv, av):
        if cv > av:
            return "Chances of GO DOWN"
        elif cv < av:
            return "Chances of GO UP"
        else:
            return "Volume is at the average level"


    cv = volume[-1] 
    av = avgv(volume, 3)

    result2 = anav(cv, av)
    print(result2)

    #-----------------------------------------FIBONACCI RETRACEMENT INDICATOR AND AI-------------------------------------


    def fr(high, low):
        ln1 = [0, 23.6, 38.2, 50, 61.8, 78.6]  
        d7 = high - low  
        rl1 = [low + (level / 100) * d7 for level in ln1]
        return rl1


    rl = fr(max(high), min(low))


    def fd6(price, rl9):
        if price > rl9[3]:  
            return "Up"
        elif price < rl9[2]:  
            return "Down"
        else:
            return "Neutral"  

    pk=[]
    for jk in closing_prices:
        pk.append(jk)

    direction4 = fd6(pk[-1], rl)
    print(f"The suggested direction is {direction4}.")

    #--------------------------------------------------ALL INDICATOR INSERTED IN MYSQL---------------------------------------------------------------

    query1 = "INSERT INTO final (mavg, rsi, volume, fabr, avgp) VALUES (%s, %s, %s, %s, %s)"
    values1=(result1,aqw,result2,direction4,zx2)
    cr1.execute(query1,values1)
    cn2.commit()
    cr1.close()
    cn2.close()
    print("data inserted")

    #--------------------------------------------PLOTING OF GRAPHS-----------------------------------------------------------------


    # Plot the closing prices
    ax1 = fig.add_subplot(gs[0 ,:])
    ax1.plot(closing_prices)
    ax1.plot(p1)  
    ax1.plot(p2)
    ax1.plot(vwap,label="Avg Price")
    ax1.legend()
    ax1.grid()


    ax2 = fig.add_subplot(gs[1, 0])
    ax2.plot(l12,label="RSI")
    ax2.legend()
    ax2.grid()

    ax3 = fig.add_subplot(gs[1, 1])
    ax3.plot(volume,label="VOLUME")
    ax3.legend()
    ax3.grid()

    plt.subplots_adjust(hspace=0.3,wspace=0.3)



    canvas = FigureCanvasTkAgg(fig, master=window)
    canvas.draw()
    canvas.get_tk_widget().pack()
    window.mainloop()


#---------------------------------------------------------------------------------


def showai():
    import mysql.connector as mcb
    cn2 = mcb.connect(
        host="localhost",
        user="root",
        password="2006",
        database="stockmain"
    )
 
    cr1=cn2.cursor()
    cr1.execute("SELECT * FROM final ORDER BY id DESC LIMIT 1")
    rm1 = cr1.fetchmany()
    print(rm1)
    for i in rm1:
        qw1,qw2,qw3,qw4,qw5,qw6=i
    print(qw1,qw2,qw3,qw4,qw5)


    mvg1 = tk.Label(x, text="Moving Average ", font=("Calibri", 20)).place(x=650, y=225)
    rsi1 = tk.Label(x, text="RSI", font=("Calibri", 20)).place(x=650, y=310)
    volume1 = tk.Label(x, text="VOLUME ", font=("Calibri", 20)).place(x=650, y=390)
    fabr1 = tk.Label(x, text="FIBONACCI RETRACEMENT", font=("Calibri", 20)).place(x=650, y=470)
    avgp1 = tk.Label(x, text="AVERAGE PRICE ", font=("Calibri", 20)).place(x=650, y=550)

    mvg2 = tk.Label(x, text=f"{qw1}",fg="red", font=("Calibri", 20)).place(x=1000, y=225)
    rsi2 = tk.Label(x, text=f"{qw2}",fg="red", font=("Calibri", 20)).place(x=1000, y=310)
    volume2= tk.Label(x, text=f"{qw3}",fg="red", font=("Calibri", 20)).place(x=1000, y=390)
    fabr2= tk.Label(x, text=f"{qw4}",fg="red", font=("Calibri", 20)).place(x=1000, y=470)
    avgp2= tk.Label(x, text=f"{qw5}",fg="red", font=("Calibri", 20)).place(x=1000, y=550)





#-----------------------------------------------------------------------------------------------


x = tk.Tk()
x.geometry("1400x800") 

tk.Label(text="WELCOME TO -- STOCK FRIEND", background="blue", width="300", height="2",
         font=("Calibri", 30), fg="white").pack()

tk.Label(text="Please Fill The Following Details", background="white", width="200", height="2",
         font=("Arial", 20), fg="blue").pack()

email = tk.Label(x, text="USER ID", font=("Calibri", 20)).place(x=30, y=225)
pwd = tk.Label(x, text="PASSWORD", font=("Calibri", 20)).place(x=30, y=310)
stock = tk.Label(x, text="STOCK ", font=("Calibri", 20)).place(x=30, y=390)



en1 = tk.Entry(x, width=25, font='Arial 16')
en1.place(x=190, y=225)

en2 = tk.Entry(x, width=25, font='Arial 16')
en2.place(x=190, y=310)

en3 = tk.Entry(x, width=25, font='Arial 16')
en3.place(x=190, y=390)


bt1 = tk.Button(x, text="GRAPHS", bg="#0096FF", activebackground="green", activeforeground="blue", width="8",height="2", font=("calibri", 16), command=nextPage)
bt1.place(x=55, y=460)

bt2 = tk.Button(x, text="ENTER", bg="#0096FF", activebackground="green", activeforeground="red", width="8",height="2", font=("calibri", 16), command=indata)
bt2.place(x=250, y=460)

bt3 = tk.Button(x, text="SHOW RESULT", bg="#FF0000" , activebackground="green", activeforeground="red", width="35",height="2", font=("calibri", 18), command=showai)
bt3.place(x=55, y=560)



x.mainloop()
