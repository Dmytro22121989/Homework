class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B):
    pass

class E(C):
    pass

class F(D, E):
    pass

if __name__ == "__main__":
    mro_chain = [cls.__name__ for cls in F.mro()]
    print("Kolejność wyszukiwania metod (MRO) dla klasy F:")
    print(" -> ".join(mro_chain))