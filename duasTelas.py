
import random
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner


filmes_acao = ["Matrix", "Vingadores", "John Wick", "Mad Max", "Gladiador"]
filmes_comedia = ["Se Beber, Não Case", "As Branquelas", "O Máskara", "Superbad", "Click"]
filmes_animacao = ["Toy Story", "O Rei Leão", "Divertida Mente", "Shrek", "Procurando Nemo"]

favoritos = []

class BoasVindasScreen(Screen):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
		self.input_nome = TextInput(hint_text='Digite seu nome', multiline=False, size_hint=(1, 0.2), font_size=20)
		btn = Button(text='Continuar', size_hint=(1, 0.2), font_size=20)
		btn.bind(on_release=self.ir_para_sugestao)
		layout.add_widget(Label(text='Bem-vindo!', font_size=28, size_hint=(1, 0.2)))
		layout.add_widget(self.input_nome)
		layout.add_widget(btn)
		self.add_widget(layout)

	def ir_para_sugestao(self, instance):
		nome = self.input_nome.text.strip()
		if nome != '':
			self.manager.get_screen('sugestao').set_nome(nome)
			self.manager.current = 'sugestao'


class SugestaoScreen(Screen):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		self.nome = ''
		layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
		self.label_nome = Label(text='', font_size=24, size_hint=(1, 0.18))
		self.spinner = Spinner(
			text='Escolha o gênero',
			values=('Ação', 'Comédia', 'Animação'),
			size_hint=(1, 0.15),
			font_size=20
		)
		btn = Button(text='Sugerir Filme', size_hint=(1, 0.15), font_size=20)
		btn.bind(on_release=self.sugerir)
		btn_fav = Button(text='Ver Favoritos', size_hint=(1, 0.12), font_size=18)
		btn_fav.bind(on_release=self.ir_para_favoritos)
		btn_voltar = Button(text='Voltar', size_hint=(1, 0.12), font_size=18)
		btn_voltar.bind(on_release=self.voltar)
		self.label_filme = Label(text='', font_size=22, size_hint=(1, 0.2))
		self.btn_add_fav = Button(text='Adicionar aos Favoritos', size_hint=(1, 0.12), font_size=18)
		self.btn_add_fav.bind(on_release=self.add_favorito)
		self.btn_add_fav.disabled = True
		layout.add_widget(self.label_nome)
		layout.add_widget(self.spinner)
		layout.add_widget(btn)
		layout.add_widget(self.label_filme)
		layout.add_widget(self.btn_add_fav)
		layout.add_widget(btn_fav)
		layout.add_widget(btn_voltar)
		self.add_widget(layout)
		self.filme_atual = ''

	def set_nome(self, nome):
		self.nome = nome
		self.label_nome.text = 'Olá, ' + nome + '! Escolha um gênero de filme:'
		self.label_filme.text = ''
		self.spinner.text = 'Escolha o gênero'
		self.btn_add_fav.disabled = True

	def sugerir(self, instance):
		genero = self.spinner.text
		if genero == 'Ação':
			filme = random.choice(filmes_acao)
		elif genero == 'Comédia':
			filme = random.choice(filmes_comedia)
		elif genero == 'Animação':
			filme = random.choice(filmes_animacao)
		else:
			self.label_filme.text = 'Por favor, selecione um gênero.'
			self.btn_add_fav.disabled = True
			return
		self.label_filme.text = 'Sua sugestão de filme de ' + genero + ' é: ' + filme + '.'
		self.filme_atual = filme
		self.btn_add_fav.disabled = False

	def add_favorito(self, instance):
		if self.filme_atual != '' and self.filme_atual not in favoritos:
			favoritos.append(self.filme_atual)
		self.btn_add_fav.disabled = True

	def ir_para_favoritos(self, instance):
		self.manager.get_screen('favoritos').atualizar(self.nome)
		self.manager.current = 'favoritos'

	def voltar(self, instance):
		self.manager.current = 'boasvindas'

class FavoritosScreen(Screen):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
		self.label_nome = Label(text='', font_size=24, size_hint=(1, 0.15))
		self.label_lista = Label(text='', font_size=20, size_hint=(1, 0.6))
		btn_voltar = Button(text='Voltar', size_hint=(1, 0.15), font_size=18)
		btn_voltar.bind(on_release=self.voltar)
		btn_reiniciar = Button(text='Reiniciar', size_hint=(1, 0.15), font_size=18)
		btn_reiniciar.bind(on_release=self.reiniciar)
		layout.add_widget(self.label_nome)
		layout.add_widget(self.label_lista)
		layout.add_widget(btn_voltar)
		layout.add_widget(btn_reiniciar)
		self.add_widget(layout)

	def atualizar(self, nome):
		self.label_nome.text = 'Favoritos de ' + nome + ':'
		if len(favoritos) > 0:
			self.label_lista.text = '\n'.join(favoritos)
		else:
			self.label_lista.text = 'Nenhum filme favorito ainda.'

	def voltar(self, instance):
		self.manager.current = 'sugestao'

	def reiniciar(self, instance):
		favoritos.clear()
		self.manager.current = 'boasvindas'


class DuasTelasApp(App):
	def build(self):
		sm = ScreenManager()
		sm.add_widget(BoasVindasScreen(name='boasvindas'))
		sm.add_widget(SugestaoScreen(name='sugestao'))
		sm.add_widget(FavoritosScreen(name='favoritos'))
		return sm

if __name__ == '__main__':
	DuasTelasApp().run()

