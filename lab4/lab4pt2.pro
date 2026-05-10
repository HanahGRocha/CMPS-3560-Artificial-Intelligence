fact(a).
fact(b).
fact(c).
fact(d).
fact(e).

z:- y, fact(d).
y:- x, fact(b), fact(e).
x:- fact(a).
l:- fact(c).
n:- l,fact(m).

