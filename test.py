import fire

class AAA:
    @staticmethod
    def add(a, b):
        return(a+b)

    def mult(self, a, b):
        return(a*b)

fire.Fire(AAA)