from django.db import models

class Team(models.Model):
    name = models.CharField('Nome', max_length=100)
    city = models.CharField('Cidade', max_length=100)
    founded = models.PositiveSmallIntegerField('Ano de fundação')
    stadium = models.CharField('Estádio', max_length=150)

    class Meta:
        verbose_name = 'Time'
        verbose_name_plural = 'Times'

    def __str__(self):
        return self.name
