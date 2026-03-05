from sympy import *
from math import *
from sympy.abc import x,y
from deep_translator import GoogleTranslator as tro
from langdetect import detect,lang_detect_exception,DetectorFactory as d,detect_langs as de
from PIL import Image,ImageFilter as iff,ImageEnhance as ie
qwerty=0
def func( ):
    y=Function("y")
    print("Type dy/dx as 'diff(y(x))' .")
    x=symbols('x')
    fp=sympify((input("Enter equation with variables x and y: ")))
    ans=dsolve(fp,y(x))
    return ans
while qwerty==0:
    print('SUPER COMPUTER MENU:-')
    print('1.Add')
    print('2.Subtract')
    print('3.Multiply')
    print('4.Divide')
    print('5.Square root')
    print('6.Factorial')
    print('7.Power')
    print('8.Trigonometry functions')
    print('9.Area')
    print('10.Inverse trigonometry functions')
    print('11.Equation')
    print('12.Log')
    print("13.ln")
    print("14.Calculus")
    print("15.Matrix")
    print("16.Language Translator")
    print("17.Differential Equation")
    print("18.Image Editor")
    ch = eval(input('enter your choice(1-18):'))
    if ch==5:
	    e=eval(input("enter a number:"))
	    print(round(sqrt(e)),3)
    if ch ==1:
        print('enter 2 number below:-')
        a=eval(input('enter number1:'))
        b=eval(input('l number2:'))
        c=a+b
        print("➕➕Sum=",c)
    elif ch ==2:
        print('enter 2 number below:-')
        a=eval(input('enter number1:'))
        b=eval(input('enter number2:'))
        c=a-b
        print("➖➖Difference=",c)
    elif ch ==3:
        print('enter 2 number below:-')
        a=eval(input('enter number1:'))
        b=eval(input('enter number2:'))
        c=a*b
        print("✖️✖️Product=",c)
    elif ch ==4:
        print('enter 2 number below:-')
        a=eval(input('enter number1:'))
        b=eval(input('enter number2:'))
        c=a/b
        print("➗➗Quotient=",c)
    elif ch==6:
        x=int(input("Enter a  number:"))
        print(factorial(x))
    elif ch==7:
        a=eval(input('enter number:'))
        b=eval(input('Power:'))
        print(a**b)
    elif ch==8:
        x=eval(input("Enter angle in radian:"))
        print("Choose trigonometric function:")
        print("1. Sin")
        print("2. Cos")
        print("3. Tan")
        print("4. Cosec")
        print("5. Sec")
        print("6. Cot")
        mj=int(input("Enter your choice (1-6): "))
        from numpy import *
        if mj==1:
            print(round(sin(x),3))
        elif mj==2:
            print(round(cos(x),3))
        elif mj==3:
            print(round(tan(x),3))
        elif mj==4:
            print(round(sin(x)**(-1),3))
        elif mj==5:
            print(round(cos(x)**(-1),3))
        elif mj==6:
            print(round(tan(x)**(-1),3))
    elif ch==9:
            print("1. Square")
            print("2. Triangle")
            print("3.Parallelogram")
            print("4. Rhombus")
            print("5. Rectangle")
            print("6. Circle")
            print("7. Trapezium")
            print("8. Ellipse")
            a= eval(input("enter your choice (1-8): "))
            if a==1:
                x=eval(input("Enter side:"))
                print(round(x**2,3),"unit²")
            elif a==2:
                    a=eval(input("Enter side 1"))
                    b=eval(input("Enter side 2:"))
                    c=eval(input("Enter side 3:"))
                    r=(a+b+c)/2
                    u=r*(r-a)*(r-b)*(r-c)
                    o=sqrt(u)
                    print(round(o,3),"unit²")
            elif a==3:
                    x=eval(input("Enter base:"))
                    y=eval(input("enter height:"))
                    print(round(x*y),3,"unit²")
            elif a==4:
                    x=eval(input("enter diagonal1:"))
                    y=eval(input("enter diagonal2:"))
                    print(round((x*y)/2,3),"unit²")
            elif a==5:
                    x=eval(input("Enter side 1:"))
                    y=eval(input("Enter side 2:"))
                    print(round(x*y,3),"unit²")
            elif a==6:
                    x=eval(input("Enter radius:"))
                    print(round(pi*x**2,2),"unit²")
            elif a==7:
                    x=eval(input("Enter parallel side 1:"))
                    y=eval(input("Enter parallel side 2:"))
                    z=eval(input("Enter height:"))
                    print(round((z*(x+y))/2,2),"unit²")
            elif a==8:
                    x=eval(input("Enter half the side of major axis:"))
                    y=eval(input("Enter half the side of minor axis:"))
                    print(round(pi*x*y,3),"unit²")   
    elif ch==10:
        from numpy import *
        so=eval(input("Enter the value: "))
        print("1. Sin inverse")
        print("2. Cos inverse")
        print("3. Tan inverse")
        print("4. Cosec inverse")
        print("5. Sec inverse")
        print("6. Cot inverse")
        gj=int(input("Enter your choice (1-6): "))
        if gj==1:
            print(round(asin(so),3))
        elif gj==2:
            print(round(acos(so),3))
        elif gj==3:
            print(round(atan(so),3))
        elif gj==4:
            print(round(asin(1/so),3))
        elif gj==5:
            print(round(acos(1/so),3))
        elif gj==6:
            print(round(atan(1/so),3))
    elif ch==11:
        foc=eval(input("Enter equation in variable x: "))
        kl=solve(foc)
        for m in range(len(kl)):
            print("Root"+str(m+1),"= ",kl[m])
    elif ch==12:
        x=float(input('Enter a number: '))
        base=float(input("Enter base: "))
        print(round((log(x,base)),3))
    elif ch==13:
        x=float(input('Enter a number: '))
        print(round((log(x))),3)
    elif ch==14:
        print("1. Differentiation")
        print("2. Integration ")
        ch=int(input("Enter choice (1-2): "))
        if ch==2:
            f=input("enter expression(in terms of x) ")
            print("1. With limits")
            print("2. Without limits")
            kol=int(input("Enter choice (1-2): "))
            if kol==1:
                m=eval(input("Enter upper limit: "))
                n=eval(input("Enter lower limit: "))
                print(integrate(f,(x,n,m)))
            else:
                print(integrate(f,x))
        elif ch==1:
            print("Type Order of derivative")
            o=int(input("Enter choice "))
            f=input("Enter expression (in terms of x)  ")
            print(diff(f,x,o))
    elif ch==15:
        
        from sympy import *
        print("Enter your choice: ")
        print("1.Add")
        print("2.Subtract")
        print("3.Multiply")
        print("4.Power")
        print("5.Determinant")
        print("6.Adjoint")
        print("7.Inverse")
        print("8.Row Echelon Form")
        print("9.Reduced Row Echelon form")
        er=int(input("Enter the choice (1-8): "))
        if er==1:
            l1=[ ]
            l2=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l1.append(s)
            for k in range(up):
                    print("Enter list",k+1,": ")
                    s=eval(input("Enter in square brackets: "))
                    l2.append(s)
                    m1=Matrix(l1)
                    m2=Matrix(l2)   
                    print(m1+m2)
        elif er==2:
            l1=[ ]
            l2=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l1.append(s)
            for k in range(up):
                    print("Enter list",k+1,": ")
                    s=eval(input("Enter in square brackets: "))
                    l2.append(s)
                    m1=Matrix(l1)
                    m2=Matrix(l2)
                    print(m1-m2)
        elif er==3:
            l1=[ ]
            l2=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l1.append(s)
            up1=int(input("Enter number of columns: ")) 
            for k in range(up1):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l2.append(s)
            m1=Matrix(l1)
            m2=Matrix(l2)
            print(m1*m2)
        elif er==4:
            l=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l.append(s)
            m=Matrix(l) 
            som=int(input("Enter power: "))
            print(m**som)  
        elif er==5:
            l=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l.append(s)
            m=Matrix(l)
            print("Determinant is",det(m))
        elif er==6:
            l=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l.append(s)
            m=Matrix(l)
            print(m.adjugate( ))
        elif er==7:
            l=[ ]
            up=int(input("Enter number of columns: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l.append(s)
            m=Matrix(l)
            if det(m)!=0:
                print(m**(-1))
            else:
                print("Given matrix's determinant is 0. Thus inverse do not exist.")
        elif er==8:
            l=[ ]
            up=int(input("Enter how many columns you want to enter: "))
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l.append(s)
            m=Matrix(l)
            print(m.echelon_form( ))
        elif er==9:
            up=int(input("Enter how many columns you want to enter: "))
            l=[ ]
            for k in range(up):
                print("Enter list",k+1,": ")
                s=eval(input("Enter in square brackets: "))
                l.append(s)
            m=Matrix(l)
            print(m.rref( ))
    elif ch==16:
        text=input("Enter sentence to translate: ")
        trans=tro(source="auto",target="en")
        klm=trans.translate(text)
        print("Translated text is:-\n",klm)
        d.seed=0
        try:
            lang=detect(text)
            print("Detected language ISO 639-1 code is ",lang)
            print("Probability of correct detection per language is ",de(text))
        except lang_detect_exception.LangDetectException as err:
            print("No such language exists.")    
    elif ch==17:
        print(func( ))
    elif ch==18:
        print("1. Create a new image")
        print("2. Modify an existing image")
        gok=int(input("Enter your choice (1-2): "))
        global imge
        if gok==1:
            wid=int(input("Enter width: "))
            hei=int(input("Enter height: "))
            col=input("Enter colour: ")
            colr=col.title()
            doc=dict(Red=(255,0,0),Green=(0,255,0),Blue=(0,0,255),White=(255,255,255),Black=(0,0,0), Yellow=(255,255,0),Magneta=(255,0,255),Cyan=(0,255,255))
            imge=Image.new("RGB",(wid,hei),doc[colr])
            sve=input("Enter name of image: ")
            tpy=input("Enter format of image: ")
            sve=sve+"."+tpy
            imge.save(sve)
            print("Image is created and saved.")
        elif gok==2:
          x=input("Enter file path: ")
          img=Image.open(x)
          print("Details of the image are: ")
          print("Format: ",img.format)
          print("Width: ",img.size[0])
          print("Height: ",img.size[1])
          print("Image mode: ",img.mode)
          imge=img.copy()
          chal=input("Press ENTER to continue")
          qwe=0
          while qwe==0:
            print("1. Crop")
            print("2. Resize")
            print("3. Rotate")
            print("4. Brightness")
            print("5. Contrast")
            print("6. Sharpness")
            print("7. Highlight edge")
            print("8. Adding 3D effect")
            print("9. Detect edges")
            print("10. Save")
            kop=int(input("Enter your choice (1-10): "))
            if kop==1:
                  print("Enter values of part for cropping: ")
                  r=int(input("Enter for right part: "))
                  l=int(input("Enter for left part: "))
                  t=int(input("Enter for top part: "))
                  b=int(input("Enter for down part: "))
                  imge.crop((l,t,r,b))
                  print("Save the image or continue to modify")
            elif kop==2:
                  w=int(input("Enter new width: "))
                  h=int(input("Enter new height: "))
                  imge.resize((w,h))
                  print("Save the image or continue to modify")
            elif kop==3:
                  print("1. Clockwise")
                  print("2. Anticlockwise")
                  bos=int(input("Enter your choice (1-2): "))
                  mo=float(input("Enter angle (in degree): "))
                  if bos==1:
                        an=mo
                  elif bos==2:
                        an=mo*(-1)
                  else:
                        print("Invalid choice!!!")
                  imge.rotate(an)
                  print("Save the image or continue to modify")
            elif kop==4:
                  enh=ie.Brightness(img)
                  print("1. Increase")
                  print("2. Decrease")
                  fuk=int(input("Enter your choice (1-2): "))
                  if fuk==1:
                        hy=float(input("Enter percentage by which to brighten the image: "))
                        enh.enhance(1+(hy/100))
                        print("Save the image or continue to modify")
                  elif fuk==2:
                        hy=float(input("Enter percentage by which to darken the image: "))
                        enh.enhance(1-(hy/100))
                        print("Save the image or continue to modify")
                  else:
                       print("Invalid Choice!!!")
            elif kop==5:
                  enh=ie.Contrast(img)
                  print("1. Increase")
                  print("2. Decrease")
                  fuk=int(input("Enter your choice (1-2): "))
                  if fuk==1:
                        hy=float(input("Enter percentage by which to increase the contrast: "))
                        enh.enhance(1+(hy/100))
                        print("Save the image or continue to modify")
                  elif fuk==2:
                        hy=float(input("Enter percentage by which to decrease the contrast: "))
                        enh.enhance(1-(hy/100))
                        print("Save the image or continue to modify")
            elif kop==6:
                  enh=ie.Sharpness(img)
                  print("1. Increase")
                  print("2. Decrease")
                  fuk=int(input("Enter your choice (1-2): "))
                  if fuk==1:
                        hy=float(input("Enter percentage by which to increase sharpness: "))
                        enh.enhance(1+(hy/100))
                        print("Save the image or continue to modify")
                  elif fuk==2:
                        hy=float(input("Enter percentage by which to decrease the sharpness: "))
                        enh.enhance(1-(hy/100))
                        print("Save the image or continue to modify")
            elif kop==7:
                       imge.filter(iff.CONTOUR)
                       print("Save the image or continue to modify")
            elif kop==8:
                       imge.filter(iff.EMBOSS)
                       print("Save the image or continue to modify")
            elif kop==9:
                       imge.filter(iff.FIND_EDGES)
                       print("Save the image or continue to modify")
          
            elif kop==10:
                       sve=input("Enter name of image: ")
                       tpy=input("Enter format of image: ")
                       sve=sve+"."+tpy
                       imge.save(sve)
                       print("Image is saved.")
                       break
    hj=input("Press 'Enter' to return back to SUPER COMPUTER MENU: ")