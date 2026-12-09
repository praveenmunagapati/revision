"""Level 4 Mathematics Play Lab (ages 6–10). Standard-library Python only."""
from fractions import Fraction
from math import isqrt

def read_int(prompt, default):
    s = input(prompt).strip()
    try: return int(s) if s else default
    except ValueError:
        print("Invalid integer; using", default)
        return default

def number_system():
    n = read_int("Enter a whole number [3482]: ", 3482)
    s = str(abs(n))
    print("Expanded form:", " + ".join(str(int(d)*10**(len(s)-i-1)) for i,d in enumerate(s)))
    x = read_int("Check prime number [29]: ", 29)
    prime = x >= 2 and all(x % d for d in range(2, isqrt(x)+1))
    print(x, "is prime" if prime else "is not prime")
    if x > 0: print("Factors:", [d for d in range(1,x+1) if x%d == 0])
    print("Divisibility rules for", x, "-> by 2:", x % 2 == 0, "| by 3 (digit sum):", sum(int(d) for d in str(abs(x))) % 3 == 0, "| by 5:", x % 5 == 0, "| by 9:", sum(int(d) for d in str(abs(x))) % 9 == 0, "| by 10:", x % 10 == 0)

def arithmetic():
    a, b = read_int("First number [24]: ",24), read_int("Second number [6]: ",6)
    print("Addition:",a+b," Subtraction:",a-b," Multiplication:",a*b)
    if b: print("Division:",a/b," Remainder:",a%b)
    else: print("Division by zero is undefined.")

def fractions():
    a,b = read_int("Numerator [1]: ",1),read_int("Denominator [4]: ",4)
    if not b: print("Denominator cannot be zero."); return
    f=Fraction(a,b)
    print("Simplified:",f," Decimal:",float(f)," Percentage:",float(f)*100,"%")
    # Ratio and proportion
    from math import gcd
    g = gcd(abs(a), abs(b))
    print(f"Ratio {a}:{b} simplifies to {a//g}:{b//g}; scaled x3 -> {3*(a//g)}:{3*(b//g)}")

def geometry():
    for name, desc in {"Triangle":"3 sides","Square":"4 equal sides","Rectangle":"opposite sides equal","Pentagon":"5 sides","Hexagon":"6 sides","Circle":"curved boundary"}.items():
        print(name,":",desc)
    l,w=read_int("Rectangle length [8]: ",8),read_int("Width [3]: ",3)
    print("Perimeter:",2*(l+w),"units; Area:",l*w,"square units")
    print("Points, lines, rays & angles: point (location), segment (2 endpoints), ray (1 endpoint), acute (<90 deg), right (=90 deg), obtuse (>90 deg).")
    print("Symmetry: a square has 4 lines of symmetry; a non-square rectangle has 2.")
    print("3D examples: cube/dice, cuboid/box, sphere/ball, cylinder/can, cone/party hat.")

def measurement():
    cm=read_int("Centimetres [125]: ",125); g=read_int("Grams [1500]: ",1500)
    ml=read_int("Millilitres [750]: ",750); mins=read_int("Minutes [135]: ",135)
    print(cm,"cm =",cm/100,"m")
    print(g,"g =",g/1000,"kg")
    print(ml,"mL =",ml/1000,"L")
    print(mins,"minutes =",mins//60,"hours and",mins%60,"minutes")
    c_temp = read_int("Temperature in Celsius [25]: ", 25)
    print(f"{c_temp} C = {c_temp * 9 / 5 + 32:.1f} F (water freezes at 0 C, boils at 100 C)")
    cents = read_int("Money amount in cents [275]: ", 275)
    print(f"{cents} cents = ${cents / 100:.2f}; change from $5.00 = ${(500 - cents) / 100:.2f}")

def patterns():
    start=read_int("Start [2]: ",2); step=read_int("Step [3]: ",3); count=read_int("Terms [8]: ",8)
    print([start+i*step for i in range(max(0,min(count,30)))])
    print("Explain the rule; try adding, subtracting, multiplying or repeating colours.")

def data_graphs():
    names=["Apple","Banana","Mango","Orange"]; counts=[]
    for name in names: counts.append(max(0,read_int(name+" votes [3]: ",3)))
    for name,n in zip(names,counts): print(f"{name:8} {'#'*min(n,50)} ({n})")
    if sum(counts):
        print("Total:",sum(counts),"Most popular:",names[counts.index(max(counts))])

def algebra():
    total=read_int("Total in x + known = total [17]: ",17)
    known=read_int("Known number [9]: ",9)
    x=total-known
    print("x =",x," Check:",x,"+",known,"=",total)

def word_problems():
    groups=read_int("Number of bags [4]: ",4); each=read_int("Objects in each [5]: ",5)
    print("Total objects:",groups*each)
    print("Challenge: 23 stickers - 6 given away =",23-6)

def coordinates():
    x=read_int("x coordinate [3]: ",3); y=read_int("y coordinate [2]: ",2)
    print("Point:",(x,y),"Manhattan grid distance from origin:",abs(x)+abs(y))
    print("On graph paper, x moves horizontally and y vertically.")

def quiz():
    questions=[("8 x 4?", "32"),("Half of 18?", "9"),("Sides in a hexagon?", "6"),
               ("Next: 3, 6, 9, 12?", "15"),("100 cm in metres?", "1"),("x+5=12; x?", "7")]
    score=0
    for q,a in questions:
        if input(q+" ").strip()==a: print("Correct!"); score+=1
        else: print("Answer:",a)
    print("Score:",score,"/",len(questions))

LESSONS=[("Number system",number_system),("Four operations",arithmetic),
("Fractions and decimals",fractions),("Geometry",geometry),("Measurement",measurement),
("Patterns and sequences",patterns),("Data and graphs",data_graphs),
("Early algebra",algebra),("Word problems",word_problems),
("Coordinates and spatial reasoning",coordinates),("Mixed quiz",quiz)]

def main():
    while True:
        print("\\n"+"="*58+"\\nLEVEL 4 MATHEMATICS PLAY LAB — AGES 6–10\\n"+"="*58)
        for i,(name,_) in enumerate(LESSONS,1): print(f"{i:2}. {name}")
        print(" 0. Exit")
        try: choice=int(input("Choose a lesson: "))
        except ValueError: print("Enter a menu number."); continue
        if choice==0: print("Keep exploring mathematics!"); break
        if 1<=choice<=len(LESSONS):
            LESSONS[choice-1][1](); input("\\nPress Enter to continue...")
        else: print("Choose 0 to",len(LESSONS))

if __name__=="__main__": main()
