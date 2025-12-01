from django.db import models

class Participante(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nome


class Evento(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    data = models.DateField()
    participantes = models.ManyToManyField(Participante, blank=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo

    @property
    def total_participantes(self):
        return self.participantes.count()
