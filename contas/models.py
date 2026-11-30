from django.db import models


class Conta(models.Model):
    descricao = models.CharField(max_length=200)
    valor = models.FloatField()
    vencimento = models.CharField(max_length=10)
    paga = models.BooleanField(default=False)

    def __str__(self):
        return self.descricao
