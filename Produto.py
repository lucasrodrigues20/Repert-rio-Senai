class Produto:
    def __init__(self, nome, preço, estoque):
        self.__nome = ""
        self.__preço = 0.0
        self.__estoque = 0
        self.set_estoque(estoque)
        self.set_nome(nome)
        self.set_preço(preço)
        self.set_total()

        def get__nome(self): return self.__nome

        def get__preço(self): return self.__preço

        def get__estoque(self): return self.__estoque

        def get__total(self): return self.__total

        def set_total(self):
            self.__total = self.__preço * self.__estoque

        def set_nome(self, nome): 
                if isinstance(nome, str) and len(nome) >= 2 and len(nome) <= 100:
                    self.__nome = nome
                else:
                    print("Nome fora do escopo, operação não realizada!")

        def set_preço(self, valor):
             if valor >= 0:
                  self.__preço = valor
             else:
                print("Preço não pode ser zero")

        def exibir(self): 
             print(f"Produtos: {self.get__nome()}")
             print(f"Preço:    {self.get__preço():.2f}")
             print(f"Total do Estoque:  {self.__estoque()} unidades.")
             print(f"O valor total do produto ; {self.get__total():.2f}")
             print("-" * 80)

p1 = Produto("Biscoito", 2.50, 50)
p2 = Produto("Açucar", 5.50, 20)

