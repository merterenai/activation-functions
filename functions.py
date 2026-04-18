import math

def tanh(x):
    x = float(x)
    out = math.sinh(x) / math.cosh(x)
    return out


def relu(x):
    x = float(x)
    out = max(0,x)
    return out

def gelu(x):
    x = float(x)
    out = 0.5 * x * (1+math.erf(x/math.sqrt(2)))
    return out
def leakyrelu(x):
    x = float(x)
    out = max(0.1 * x,x)
    return out
def sigmoid(x):
    x = float(x)
    out = 1/(1+math.exp(-x))
    return out
def swish(x):
    x = float(x)
    out = x * sigmoid(x)
    return out

def elu(x,alpha=1.0):
    x = float(x)
    if x >= 0:
        out = x
    else:
        out = alpha * (math.exp(x)-1)
    return out
list_numbers = [5,2,3,7,8,-2,192,-10,0,5,-1,-100,50]
for i in list_numbers:

    print(f"tanh {i}" , tanh(i))
    print(f"relu {i}",relu(i))
    print(f"Gelu {i}",gelu(i))
    print(f"leakyrelu {i}",leakyrelu(i))
    print(f"sigmoid {i}",sigmoid(i))
    print(f"swish {i}",swish(i))
    print(f"elu {i}",elu(i))
    print("------------------")
