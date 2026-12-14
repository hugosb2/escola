from django.test import TestCase
from django.urls import reverse

from .models import Aluno


class PesquisarAlunoTests(TestCase):
    def test_search_without_term_returns_empty_results(self):
        response = self.client.get(reverse('pesquisar_alunos'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Nenhum aluno encontrado.')

    def test_search_matches_name_case_insensitively(self):
        Aluno.objects.create(
            nome='Ana Silva',
            matricula='2026001',
            idade=20,
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua das Flores',
        )

        response = self.client.get(reverse('pesquisar_alunos'), {'nome': 'ANA'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ana Silva')
