#unit converter
for i in range(999999):#repeats for a large number of times unless exited(number is random)
  print("Unit conversion options:\n 1. Length   2. Mass   3. Time   4. Speed   5. Force    6. Energy   7. Temperature 0.Exit ")
  choice=int(input("Enter the conversion you want to do by typing the corresponding number:"))
  if 0<=choice<=7:
    if choice==1:
      print("Available units:\n1. mm 2. cm 3. m 4. km 5. inch 6. foot  7. mile ")
      fromm=int(input("Enter the corresponding digit of the unit FROM which you are coverting:"))
      to=int(input("Enter the corresponding digit of the unit TO which you are coverting:"))
      if 0<=fromm<=7 and 0<=to<=7:
        if fromm==1 and to==2:
          mm=float(input("milimeter="))
          print("centimeter=",mm/10)
        elif fromm==1 and to==3:
          mm=float(input("milimeter="))
          print("metre=",mm/1000)
        elif fromm==1 and to==4:
          mm=float(input("milimeter="))
          print("kelometre=",mm/1000000)
        elif fromm==1 and to==5:
          mm=float(input("milimeter="))
          print("inch=",mm/25.4)
        elif fromm==1 and to==6:
          mm=float(input("milimeter="))
          print("foot=",mm/304.8)
        elif fromm==1 and to==7:
          mm=float(input("milimeter="))
          print("mile=",mm/1609344)
        elif fromm==2 and to==1:
          cm=float(input("centimeter="))
          print("millimeter=",cm*10)
        elif fromm==2 and to==3:
          cm=float(input("centimeter="))
          print("metre=",cm/100)
        elif fromm==2 and to==4:
          cm=float(input("centimeter="))
          print("kilometre=",cm/100000)
        elif fromm==2 and to==5:
          cm=float(input("centimeter="))
          print("inch=",cm/2.54)
        elif fromm==2 and to==6:
          cm=float(input("centimeter="))
          print("foot=",cm/30.48)
        elif fromm==2 and to==7:
          cm=float(input("centimeter="))
          print("mile=",cm/160934.4)
        elif fromm==3 and to==1:
          m=float(input("metre="))
          print("millimeter=",m*1000)
        elif fromm==3 and to==2:
          m=float(input("metre="))
          print("centimeter=",m*100)
        elif fromm==3 and to==4:
          m=float(input("metre="))
          print("kilometre=",m/1000)
        elif fromm==3 and to==5:
          m=float(input("metre="))
          print("inch=",m/0.0254)
        elif fromm==3 and to==6:
          m=float(input("metre="))
          print("foot=",m/0.3048)
        elif fromm==3 and to==7:
          m=float(input("metre="))
          print("mile=",m/1609.344)
        elif fromm==4 and to==1:
          km=float(input("kilometre="))
          print("millimeter=",km*1000000)
        elif fromm==4 and to==2:
          km=float(input("kilometre="))
          print("centimeter=",km*100000)
        elif fromm==4 and to==3:
          km=float(input("kilometre="))
          print("metre=",km*1000)
        elif fromm==4 and to==5:
          km=float(input("kilometre="))
          print("inch=",km/0.0000254)
        elif fromm==4 and to==6:
          km=float(input("kilometre="))
          print("foot=",km/0.0003048)
        elif fromm==4 and to==7:
          km=float(input("kilometre="))
          print("mile=",km/1.609344)
        elif fromm==5 and to==1:
          inch=float(input("inch="))
          print("millimeter=",inch*25.4)
        elif fromm==5 and to==2:
          inch=float(input("inch="))
          print("centimeter=",inch*2.54)
        elif fromm==5 and to==3:
          inch=float(input("inch="))
          print("metre=",inch*0.0254)
        elif fromm==5 and to==4:
          inch=float(input("inch="))
          print("kilometre=",inch*0.0000254)
        elif fromm==5 and to==6:
          inch=float(input("inch="))
          print("foot=",inch/12)
        elif fromm==5 and to==7:
          inch=float(input("inch="))
          print("mile=",inch/63360)
        elif fromm==6 and to==1:
          foot=float(input("foot="))
          print("millimeter=",foot*304.8)
        elif fromm==6 and to==2:
          foot=float(input("foot="))
          print("centimeter=",foot*30.48)
        elif fromm==6 and to==3:
          foot=float(input("foot="))
          print("metre=",foot*0.3048)
        elif fromm==6 and to==4:
          foot=float(input("foot="))
          print("kilometre=",foot*0.0003048)
        elif fromm==6 and to==5:
          foot=float(input("foot="))
          print("inch=",foot*12)
        elif fromm==6 and to==7:
          foot=float(input("foot="))
          print("mile=",foot/5280)
        elif fromm==7 and to==1:
          mile=float(input("mile="))
          print("millimeter=",mile*1609344)
        elif fromm==7 and to==2:
          mile=float(input("mile="))
          print("centimeter=",mile*160934.4)
        elif fromm==7 and to==3:
          mile=float(input("mile="))
          print("metre=",mile*1609.344)
        elif fromm==7 and to==4:
          mile=float(input("mile="))
          print("kilometre=",mile*1.609344)
        elif fromm==7 and to==5:
          mile=float(input("mile="))
          print("inch=",mile*63360)
        elif fromm==7 and to==6:
          mile=float(input("mile="))
          print("foot=",mile*5280)
        elif fromm==to:
          print("Same unit, no conversion needed")
        else:
          print("Please enter correct corresponding number from 1 to 7")
    elif choice==2:
      print("Available units:\n1. mg 2. g 3. kg 4. pound ")
      fromm=int(input("Enter the corresponding digit of the unit FROM which you are coverting:"))
      to=int(input("Enter the corresponding digit of the unit TO which you are coverting:"))
      if 1<=fromm<=4 and 1<=to<=4:
        if fromm==to:
          print("Same unit, no conversion needed")
        elif fromm==1 and to==2:
          mg=float(input("milligram="))
          print("gram=",mg/1000)
        elif fromm==1 and to==3:
          mg=float(input("milligram="))
          print("kilogram=",mg/1000000)
        elif fromm==1 and to==4:
          mg=float(input("milligram="))
          print("pound=",mg/453592.37)
        elif fromm==2 and to==1:
          g=float(input("gram="))
          print("milligram=",g*1000)
        elif fromm==2 and to==3:
          g=float(input("gram="))
          print("kilogram=",g/1000)
        elif fromm==2 and to==4:
          g=float(input("gram="))
          print("pound=",g/453.59237)
        elif fromm==3 and to==1:
          kg=float(input("kilogram="))
          print("milligram=",kg*1000000)
        elif fromm==3 and to==2:
          kg=float(input("kilogram="))
          print("gram=",kg*1000)
        elif fromm==3 and to==4:
          kg=float(input("kilogram="))
          print("pound=",kg/0.45359237)
        elif fromm==4 and to==1:
          pound=float(input("pound="))
          print("milligram=",pound*453592.37)
        elif fromm==4 and to==2:
          pound=float(input("pound="))
          print("gram=",pound*453.59237)
        elif fromm==4 and to==3:
          pound=float(input("pound="))
          print("kilogram=",pound*0.45359237)
      else:
        print("Please enter correct corresponding number from 1 to 4")
    elif choice==3:
      print("Available units:\n1. ms 2. second 3. minute 4. hour 5.day ")
      fromm=int(input("Enter the corresponding digit of the unit FROM which you are coverting:"))
      to=int(input("Enter the corresponding digit of the unit TO which you are coverting:"))
      if 1<=fromm<=5 and 1<=to<=5:
        if fromm==to:
          print("Same unit, no conversion needed")
        elif fromm==1 and to==2:
          ms=float(input("millisecond="))
          print("second=",ms/1000)
        elif fromm==1 and to==3:
          ms=float(input("millisecond="))
          print("minute=",ms/60000)
        elif fromm==1 and to==4:
          ms=float(input("millisecond="))
          print("hour=",ms/3600000)
        elif fromm==1 and to==5:
          ms=float(input("millisecond="))
          print("day=",ms/86400000)
        elif fromm==2 and to==1:
          second=float(input("second="))
          print("millisecond=",second*1000)
        elif fromm==2 and to==3:
          second=float(input("second="))
          print("minute=",second/60)
        elif fromm==2 and to==4:
          second=float(input("second="))
          print("hour=",second/3600)
        elif fromm==2 and to==5:
          second=float(input("second="))
          print("day=",second/86400)
        elif fromm==3 and to==1:
          minute=float(input("minute="))
          print("millisecond=",minute*60000)
        elif fromm==3 and to==2:
          minute=float(input("minute="))
          print("second=",minute*60)
        elif fromm==3 and to==4:
          minute=float(input("minute="))
          print("hour=",minute/60)
        elif fromm==3 and to==5:
          minute=float(input("minute="))
          print("day=",minute/1440)
        elif fromm==4 and to==1:
          hour=float(input("hour="))
          print("millisecond=",hour*3600000)
        elif fromm==4 and to==2:
          hour=float(input("hour="))
          print("second=",hour*3600)
        elif fromm==4 and to==3:
          hour=float(input("hour="))
          print("minute=",hour*60)
        elif fromm==4 and to==5:
          hour=float(input("hour="))
          print("day=",hour/24)
        elif fromm==5 and to==1:
          day=float(input("day="))
          print("millisecond=",day*86400000)
        elif fromm==5 and to==2:
          day=float(input("day="))
          print("second=",day*86400)
        elif fromm==5 and to==3:
          day=float(input("day="))
          print("minute=",day*1440)
        elif fromm==5 and to==4:
          day=float(input("day="))
          print("hour=",day*24)
      else:
        print("Please enter correct corresponding number from 1 to 5")
    elif choice==4:
      print("Available units:\n1. m/s 2. km/h 3. mph")
      fromm=int(input("Enter the number of the unit to convert FROM:"))
      to=int(input("Enter the number of the unit to convert TO:"))
      if 1<=fromm<=3 and 1<=to<=3:
        if fromm==to:
          print("Same unit, no conversion needed")
        elif fromm==1 and to==2:
          ms=float(input("m/s="))
          print("km/h=",ms*3.6)
        elif fromm==1 and to==3:
          ms=float(input("m/s="))
          print("mph=",ms/0.44704)
        elif fromm==2 and to==1:
          kmh=float(input("km/h="))
          print("m/s=",kmh/3.6)
        elif fromm==2 and to==3:
          kmh=float(input("km/h="))
          print("mph=",kmh/1.609344)
        elif fromm==3 and to==1:
          mph=float(input("mph="))
          print("m/s=",mph*0.44704)
        elif fromm==3 and to==2:
          mph=float(input("mph="))
          print("km/h=",mph*1.609344)
      else:
        print("Please enter correct corresponding number from 1 to 3")
    elif choice==5:
      print("Available units:\n1. newton 2. kilonewton 3. dyne")
      fromm=int(input("Enter the number of the unit to convert FROM:"))
      to=int(input("Enter the number of the unit to convert TO:"))
      if 1<=fromm<=3 and 1<=to<=3:
        if fromm==to:
          print("Same unit, no conversion needed")
        elif fromm==1 and to==2:
          newton=float(input("newton="))
          print("kilonewton=",newton/1000)
        elif fromm==1 and to==3:
          newton=float(input("newton="))
          print("dyne=",newton*100000)
        elif fromm==2 and to==1:
          kilonewton=float(input("kilonewton="))
          print("newton=",kilonewton*1000)
        elif fromm==2 and to==3:
          kilonewton=float(input("kilonewton="))
          print("dyne=",kilonewton*100000000)
        elif fromm==3 and to==1:
          dyne=float(input("dyne="))
          print("newton=",dyne/100000)
        elif fromm==3 and to==2:
          dyne=float(input("dyne="))
          print("kilonewton=",dyne/100000000)
      else:
        print("Please enter correct corresponding number from 1 to 3")
    elif choice==6:
      print("Available units:\n1. joule 2. kJ 3. calorie 4. kcal 5. Wh 6. kWh")
      fromm=int(input("Enter the number of the unit to convert FROM:"))
      to=int(input("Enter the number of the unit to convert TO:"))
      if 1<=fromm<=6 and 1<=to<=6:
        if fromm==to:
          print("Same unit, no conversion needed")
        elif fromm==1 and to==2:
          joule=float(input("joule="))
          print("kJ=",joule/1000)
        elif fromm==1 and to==3:
          joule=float(input("joule="))
          print("calorie=",joule/4.184)
        elif fromm==1 and to==4:
          joule=float(input("joule="))
          print("kcal=",joule/4184)
        elif fromm==1 and to==5:
          joule=float(input("joule="))
          print("Wh=",joule/3600)
        elif fromm==1 and to==6:
          joule=float(input("joule="))
          print("kWh=",joule/3600000)
        elif fromm==2 and to==1:
          kj=float(input("kJ="))
          print("joule=",kj*1000)
        elif fromm==2 and to==3:
          kj=float(input("kJ="))
          print("calorie=",kj*1000/4.184)
        elif fromm==2 and to==4:
          kj=float(input("kJ="))
          print("kcal=",kj/4.184)
        elif fromm==2 and to==5:
          kj=float(input("kJ="))
          print("Wh=",kj/3.6)
        elif fromm==2 and to==6:
          kj=float(input("kJ="))
          print("kWh=",kj/3600)
        elif fromm==3 and to==1:
          cal=float(input("calorie="))
          print("joule=",cal*4.184)
        elif fromm==3 and to==2:
          cal=float(input("calorie="))
          print("kJ=",cal*4.184/1000)
        elif fromm==3 and to==4:
          cal=float(input("calorie="))
          print("kcal=",cal/1000)
        elif fromm==3 and to==5:
          cal=float(input("calorie="))
          print("Wh=",cal*4.184/3600)
        elif fromm==3 and to==6:
          cal=float(input("calorie="))
          print("kWh=",cal*4.184/3600000)
        elif fromm==4 and to==1:
          kcal=float(input("kcal="))
          print("joule=",kcal*4184)
        elif fromm==4 and to==2:
          kcal=float(input("kcal="))
          print("kJ=",kcal*4.184)
        elif fromm==4 and to==3:
          kcal=float(input("kcal="))
          print("calorie=",kcal*1000)
        elif fromm==4 and to==5:
          kcal=float(input("kcal="))
          print("Wh=",kcal*4184/3600)
        elif fromm==4 and to==6:
          kcal=float(input("kcal="))
          print("kWh=",kcal*4184/3600000)
        elif fromm==5 and to==1:
          wh=float(input("Wh="))
          print("joule=",wh*3600)
        elif fromm==5 and to==2:
          wh=float(input("Wh="))
          print("kJ=",wh*3.6)
        elif fromm==5 and to==3:
          wh=float(input("Wh="))
          print("calorie=",wh*3600/4.184)
        elif fromm==5 and to==4:
          wh=float(input("Wh="))
          print("kcal=",wh*3600/4184)
        elif fromm==5 and to==6:
          wh=float(input("Wh="))
          print("kWh=",wh/1000)
        elif fromm==6 and to==1:
          kwh=float(input("kWh="))
          print("joule=",kwh*3600000)
        elif fromm==6 and to==2:
          kwh=float(input("kWh="))
          print("kJ=",kwh*3600)
        elif fromm==6 and to==3:
          kwh=float(input("kWh="))
          print("calorie=",kwh*3600000/4.184)
        elif fromm==6 and to==4:
          kwh=float(input("kWh="))
          print("kcal=",kwh*3600000/4184)
        elif fromm==6 and to==5:
          kwh=float(input("kWh="))
          print("Wh=",kwh*1000)
      else:
         print("Please enter correct corresponding number from 1 to 6")   
    elif choice==7:
      print("Available units:\n1. Celsius 2. Fahrenheit 3. Kelvin")
      fromm=int(input("Enter the number of the unit to convert FROM:"))
      to=int(input("Enter the number of the unit to convert TO:"))
      if 1<=fromm<=3 and 1<=to<=3:
        if fromm==to:
          print("Same unit, no conversion needed")
        elif fromm==1 and to==2:
          c=float(input("Celsius="))
          print("Fahrenheit=",c*9/5+32)
        elif fromm==1 and to==3:
          c=float(input("Celsius="))
          print("Kelvin=",c+273.15)
        elif fromm==2 and to==1:
          f=float(input("Fahrenheit="))
          print("Celsius=",(f-32)*5/9)
        elif fromm==2 and to==3:
          f=float(input("Fahrenheit="))
          print("Kelvin=",(f-32)*5/9+273.15)
        elif fromm==3 and to==1:
          k=float(input("Kelvin="))
          print("Celsius=",k-273.15)
        elif fromm==3 and to==2:
          k=float(input("Kelvin="))
          print("Fahrenheit=",(k-273.15)*9/5+32)
      else:
        print("Please enter correct corresponding number from 1 to 3")
    elif choice==0:
      print("Exited convertor.")
      break
  else:
    print("Please enter correct corresponding number from 1 to 7")