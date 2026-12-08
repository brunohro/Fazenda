from django.db import models

class Tipo(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Local(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Equipamento(models.Model):
    Tipo = models.ForeignKey(Tipo, on_delete=models.CASCADE)
    Local = models.ForeignKey(Local, on_delete=models.CASCADE)
    data_compra = models.DateField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.ImageField(upload_to='equipamentos/', blank=True, null=True)

