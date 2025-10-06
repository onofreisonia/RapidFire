import random
import pygame
import time
from pygame.locals import *

pygame.init()

shot_sound = pygame.mixer.Sound("sounds/next.mp3")
pygame.mixer.Channel(0).play(pygame.mixer.Sound("sounds/bg_music.mp3"), loops=-1)
pygame.mixer.Channel(0).set_volume(0.3)

screen = pygame.display.set_mode((600, 600)) 

panel1 = pygame.Surface((screen.get_width(), 80 / 100 * screen.get_height())) 
panel1_image = pygame.image.load('img/up.jpg')
panel1_image = pygame.transform.scale(panel1_image, (panel1.get_width(), panel1.get_height()))
panel1.blit(panel1_image, (0, 0))
panel2 = pygame.Surface((screen.get_width(), 20 / 100 * screen.get_height())) 
panel2_image = pygame.image.load('img/down.jpg')
panel2_image = pygame.transform.scale(panel2_image, (panel2.get_width(), panel2.get_height()))
panel2.blit(panel2_image, (0, 0))
pygame.display.set_caption("Rapid Fire") 

icon = pygame.image.load('img/icon.png') 
pygame.display.set_icon(icon)


class Scope(pygame.sprite.Sprite):
	def __init__(self, image):
		super().__init__()
		self.image = pygame.image.load('img/scope.png')
		self.rect = self.image.get_rect()

	def shoot(self):
		global score_value
		global current_level
		global lives
		global score_until_next
		if len(pygame.sprite.spritecollide(scope, target_group, True)):
			score_value += current_level
			score_until_next-=current_level
		else:
			
			lives -= 1
			
			

	def update(self):
		self.rect.center = pygame.mouse.get_pos()

class Target(pygame.sprite.Sprite):

	def __init__(self, image, x, y):
		super().__init__()
		
		self.new_x = 0
		self.new_y = 0
		self.count = 3
		self.image = pygame.transform.scale(pygame.image.load('img/bird.png'), (100, 100))
		self.rect = self.image.get_rect()
		self.rect.x, self.rect.y = [x, y]
	
	def update(self):
		list1 = [*range(-20, 21)]
		list2 = [*range(1, 21)]

		if self.count == 0:
			self.new_x = random.choice(list1)
			self.new_y = random.choice(list2)
			self.count = 3
		self.count -= 1
		self.rect.x = self.rect.x + self.new_x
		self.rect.y = self.rect.y + self.new_y

	def move(self):
		screen.blit(self.image, (self.rect.x, self.rect.y))

score_value = 0
time_left_value = 0
level_goal_value = 0
best_score_value = 0
lives = 5
score_until_next = 0


scope = Scope("img/scope.png")
scope_group = pygame.sprite.Group()
scope_group.add(scope)
target_group = pygame.sprite.Group()


current_level = 1

running = True
finished = False
early_exit = False
inter_level_quit = False

player_name = ""
leaderboard_list = []
leaderboard = {}

f = open("players.txt", "a")

def get_leaderboard_list():
	global leaderboard_list
	global f
	data = ""
	with open('players.txt', 'r') as f:
		data = f.read()
	return data

def get_leaderboard_dictionary():
	global leaderboard_list
	global leaderboard
	for i in range(0, len(leaderboard_list)):
		if i % 2 == 0:
			leaderboard.update({leaderboard_list[i]: int(leaderboard_list[i + 1])})

def sort_dictionary():
	global leaderboard
	sorted_values = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)
	leaderboard = dict(sorted_values)

def is_player_in_dictionary():
	if player_name in leaderboard.keys():
		return True
	return False

def update_dictionary():
	global leaderboard
	# actualizez clasamentul playerilor 
	if is_player_in_dictionary():
		if best_score_value > leaderboard[player_name]:
			leaderboard[player_name] = best_score_value
	else:
		leaderboard.update({player_name: best_score_value})
	sort_dictionary()

def print_dictionary_in_file():
	#printeaaz in fisier playerii si scorurile acestora
	with open('players.txt', 'w') as f:
		for key, value in leaderboard.items(): 
			f.write('%s %s\n' % (key, value))

def define_name():
	#introduc un nume de la tastatura la inceputul programului
	global player_name
	global running
	font = pygame.font.Font('myFont.ttf', 30)
	input_box = pygame.Rect(20, 30, 300, 35)
	ok_button = pygame.Rect(320, 30, 50, 35)
	color_active = pygame.Color('lightskyblue3')
	color_passive = pygame.Color('chartreuse4')
	color = color_passive
	active = False
	ready = False
	while ready == False:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
				ready = True
			if event.type == pygame.MOUSEBUTTONDOWN:
				if input_box.collidepoint(event.pos):
					active = True
				else:
					active = False
				if ok_button.collidepoint(event.pos):
					ready = True
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_RETURN:
					ready = True
					break
				if event.key == pygame.K_BACKSPACE:
					player_name = player_name[:-1]
				else:
					if len(player_name) != 18 and active:
						player_name += event.unicode
		if active:
			color = color_active
		else:
			color = color_passive
		if len(player_name):
			ok_button_message = font.render("OK", True, (0, 0, 0))
			pygame.draw.rect(screen, (123, 233, 45), ok_button)
			screen.blit(ok_button_message, ((ok_button.x + 5, ok_button.y +5)))
			pygame.draw.rect(screen, color, input_box)
			message = font.render(player_name, True, (0, 0, 0))
			screen.blit(message, (input_box.x + 5, input_box.y +5))
		else:
			logo_image = pygame.image.load('img/basic.jpg')
			logo_image = pygame.transform.scale(logo_image, (screen.get_width(), screen.get_height()))
			screen.blit(logo_image, (0, 0))
			pygame.draw.rect(screen, color, input_box)
			message = font.render("Your name here..." + player_name, True, (0, 0,0))
			screen.blit(message, (input_box.x + 5, input_box.y +5))
		pygame.display.flip()

def change_name():
	logo_image = pygame.image.load('img/basic.jpg')
	logo_image = pygame.transform.scale(logo_image, (screen.get_width(), screen.get_height()))
	screen.blit(logo_image, (0, 0))
	define_name()

def start_game():
	global current_level
	global running
	global time_left_value
	global score_value
	global finished
	global best_score_value
	global early_exit
	global inter_level_quit
	global lives
	global score_until_next

	pygame.mouse.set_visible(False)

	font = pygame.font.SysFont('timesnewroman.ttf', 30) 

	#T-intervalele de timp corespunzatoare fiecarui nivel 
	T = [1, 0.7, 0.5]
	local_start_time = time.time()

	#setatez un timer pentru rata de update a tintelor deja generate 
	speed_event1 = pygame.USEREVENT + 1
	time_decreasing_event1 = pygame.USEREVENT + 2

	while running:
		
		if current_level == 1 and time_left_value == 0:
			time_left_value = 30
			level_goal_value = 15
			score_until_next=level_goal_value-score_value
			pygame.time.set_timer(time_decreasing_event1, 1000)
			pygame.time.set_timer(speed_event1, 100)
		elif current_level == 2 and time_left_value == 0:
			target_group.empty()
			time_left_value = 25
			level_goal_value = 90
			score_until_next=level_goal_value-score_value
			pygame.time.set_timer(time_decreasing_event1, 1000)
			pygame.time.set_timer(speed_event1, 90)
		elif current_level == 3 and time_left_value == 0:
			target_group.empty()
			time_left_value = 20
			level_goal_value = 180
			score_until_next=level_goal_value-score_value
			pygame.time.set_timer(time_decreasing_event1, 1000)
			pygame.time.set_timer(speed_event1, 80)
		
		for event in pygame.event.get():
			pressed = False
			if lives == 0:
				early_exit = True
				pressed = False
				scope_group.empty()
				panel1.blit(panel1_image, (0, 0))
				pygame.mouse.set_visible(True)
				pygame.display.update()
				no_hearts = font.render("No more lives!", True, (0, 0, 0))
				return_to_menu = font.render("Return to main menu", True, (0, 0, 0))
				lose_sound = pygame.mixer.Sound("sounds/end.wav")
				lose_sound.play()
				while pressed == False:
					screen.blit(no_hearts, (315, 545))
					screen.blit(return_to_menu, (315, 570))
					pygame.display.update()
					for event in pygame.event.get():
						if event.type == pygame.MOUSEBUTTONDOWN:
							mouse = pygame.mouse.get_pos()
							if mouse[0] > 318 and mouse[0] < 485 and mouse[1] > 550 and mouse[1] < 615:
								pressed = True
								scope_group.add(scope)
								break
			if event.type == time_decreasing_event1:
				time_left_value -= 1
				if current_level == 3 and time_left_value == 0 and score_value >= level_goal_value:
					finished = True
					if score_value >= level_goal_value:
						pressed = False
						scope_group.empty()
						panel1.blit(panel1_image, (0, 0))
						pygame.mouse.set_visible(True)
						pygame.display.update()
						won_message = font.render("Congratulations!", True, (0, 0, 0))
						return_to_menu = font.render("Return to main menu", True, (0, 0, 0))
						win_sound = pygame.mixer.Sound("sounds/win.mp3")
						win_sound.play()
						while pressed == False:
							screen.blit(won_message, (315, 545))
							screen.blit(return_to_menu, (315, 570))
							pygame.display.update()
							for event in pygame.event.get():
								if event.type == pygame.MOUSEBUTTONDOWN:
									mouse = pygame.mouse.get_pos()
									if mouse[0] > 318 and mouse[0] < 485 and mouse[1] > 550 and mouse[1] < 615:
										pressed = True
										scope_group.add(scope)
										break
					if score_value > best_score_value:
						best_score_value += score_value - best_score_value
				elif time_left_value == 0 and score_value >= level_goal_value and current_level != 3:
					scope_group.empty()
					panel1.blit(panel1_image, (0, 0))
					pygame.mouse.set_visible(True)
					pygame.display.update()
					next_lvl_message = font.render("Next level", True, (0, 0, 0))
					return_to_menu = font.render("Return to main menu", True, (0, 0, 0))
					lose_sound = pygame.mixer.Sound("sounds/next.mp3")
					lose_sound.play()
					while pressed == False:
						screen.blit(next_lvl_message, (315, 545))
						screen.blit(return_to_menu, (315, 570))
						pygame.display.update()
						for event in pygame.event.get():
							if event.type == pygame.MOUSEBUTTONDOWN:
								mouse = pygame.mouse.get_pos()
								if mouse[0] > 318 and mouse[0] < 485 and mouse[1] > 540 and mouse[1] < 565:
									pressed = True
									scope_group.add(scope)
									pygame.mouse.set_visible(False)
									break
								elif mouse[0] > 318 and mouse[0] < 485 and mouse[1] > 550 and mouse[1] < 615:
									pressed = True
									inter_level_quit = True
									scope_group.add(scope)
									break
					current_level += 1
					best_score_value += score_value - best_score_value
					level_goal = font.render("            " + str(level_goal_value) , True, (0, 0, 0))
					screen.blit(level_goal, (17, 540))
					level = font.render("            " + str(current_level), True, (0, 0, 0))
					screen.blit(level, (17, 565))
					
				elif time_left_value == 0 and score_value < level_goal_value:
					pressed = False
					scope_group.empty()
					panel1.blit(panel1_image, (0, 0))
					pygame.mouse.set_visible(True)
					pygame.display.update()
					failed_message = font.render("Level failed!", True, (0, 0, 0))
					return_to_menu = font.render("Return to main menu", True, (0, 0, 0))
					lose_sound = pygame.mixer.Sound("sounds/end.wav")
					lose_sound.play()
					while pressed == False:
						screen.blit(failed_message, (315, 545))
						screen.blit(return_to_menu, (315, 570))
						pygame.display.update()
						for event in pygame.event.get():
							if event.type == pygame.MOUSEBUTTONDOWN:
								mouse = pygame.mouse.get_pos()
								if mouse[0] > 318 and mouse[0] < 485 and mouse[1] > 560 and mouse[1] < 600:
									pressed = True
									scope_group.add(scope)
									break
			if event.type == speed_event1:
				target_group.update()
			if event.type == pygame.QUIT:
				running = False
			if time_left_value == 0 and score_value < level_goal_value:
				early_exit = True
				if score_value > best_score_value:
					best_score_value = score_value
			elif event.type == pygame.MOUSEBUTTONDOWN and pressed == False:
				scope.shoot()
				pygame.mixer.Sound.play(shot_sound)
				pygame.mixer.music.stop()

		if inter_level_quit == True or finished == True or early_exit == True:
			break

		screen.blit(panel1, (0, 0))
		screen.blit(panel2, (0, screen.get_height() - 20 / 100 * screen.get_height()))
		panel1.blit(panel1_image, (0, 0))
		
		#o sa generez random tinte noi dupa un anumit timp luat din vectorul de timpi T
		if time_left_value:
			local_end_time = time.time()
			if local_end_time - local_start_time >= T[current_level - 1]:
				for i in range(0, 4):
					x = random.randint(20, 560)
					y = random.randint(20, 100)
				new_target = Target("img/bird.png", x, y)
				target_group.add(new_target)
				target_group.update()
				local_start_time = time.time()
		
		target_group.draw(panel1)
		scope_group.update()
		scope_group.draw(panel1)
		score = font.render("              " + str(score_value) , True, (0, 0, 0))
		screen.blit(score, (17, 493))
		time_left = font.render("                     " + str(time_left_value), True, (0, 0, 0))
		screen.blit(time_left, (17, 519.5))
		level_goal = font.render("                      " + str(level_goal_value) , True, (0, 0, 0))
		screen.blit(level_goal, (17, 543))
		level = font.render("                         " + str(current_level), True, (0, 0, 0))
		screen.blit(level, (17, 572))
		heart_width = 240
		for i in range(1, lives + 1):
			pygame.draw.circle(screen, (255, 0, 0),(heart_width+200, 530), 10)
			heart_width += 25
		score_next=font.render("        "+str(score_until_next),True,(0,0,0))
		zero=font.render("0",True,(0,0,0))
		if score_until_next<0:
			screen.blit(zero,(510,490))
		else:
			screen.blit(score_next,(460,490))
		pygame.display.update()

def show_leaderboard():
	global running
	screen.fill((2, 148, 165))
	font =  pygame.font.SysFont('timesnewroman.ttf', 40) 
	font_for_players =  pygame.font.SysFont('timesnewroman.ttf', 30) 
	title = font.render("Leaderboard", True, (255, 255, 255))
	return_to_menu = font.render("Return to main menu", True, (255, 255, 255))
	screen.blit(title, (20, 20))
	screen.blit(return_to_menu, (20, 560))
	leaderboard_surface = pygame.Surface((560, 500))
	leaderboard_surface.fill((255, 255, 255))
	screen.blit(leaderboard_surface, (20, 50))
	pressed = False
	while pressed == False:
		start_height = 60
		start_width = 25
		for key, value in leaderboard.items():
			text = font_for_players.render((str(key) + " "+ str(value)), True, (0, 0, 0))
			screen.blit(text, (start_width, start_height))
			start_height += 30
			if start_height >= leaderboard_surface.get_height():
				start_height = 60
				start_width += 280
		for event in pygame.event.get():
			if event.type == pygame.MOUSEBUTTONDOWN:
				mouse = pygame.mouse.get_pos()
				if mouse[0] > 20 and mouse[0] < 300 and mouse[1] > 560 and mouse[1] < 590:
						pressed = True
			if event.type == pygame.QUIT:
				running = False
				pressed = True
		pygame.display.update()

def main_menu():
	global running
	global player_name

	if len(player_name) == 0:
		define_name()

	if running == False:
		return

	font = pygame.font.Font('myFont.ttf', 40)
	name = font.render("Welcome, " + player_name, True, (255, 255, 255))
	play = font.render("", True, (255, 255, 255))
	leaderboard = font.render("", True, (255, 255, 255))
	change = font.render("", True, (255, 255, 255))
	quit = font.render("", True, (255, 255, 255))
	screen.blit(play, (50, 370))
	screen.blit(leaderboard, (20, 440))
	screen.blit(change, (20, 480))
	screen.blit(quit, (70, 560))
	screen.blit(name, (30, 25))

	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		if event.type == pygame.MOUSEBUTTONDOWN:
			mouse = pygame.mouse.get_pos()
			if mouse[0] > 50 and mouse[0] < 100 and mouse[1] > 370 and mouse[1] < 420:
					start_game()
					break
			if mouse[0] > 20 and mouse[0] < 200 and mouse[1] > 420 and mouse[1] < 480:
				show_leaderboard()
			if mouse[0] > 20 and mouse[0] < 215 and mouse[1] > 480 and mouse[1] < 540:
				change_name()
			if mouse[0] > 50 and mouse[0] < 80 and mouse[1] > 560 and mouse[1] < 600:
				running = False
				break
	pygame.display.update()

def main():
	global running
	global finished
	global score_value
	global time_left_value
	global early_exit
	global current_level
	global target_group
	global inter_level_quit
	global lives
	
	while running:
		logo_image = pygame.image.load('img/menu.jpg')
		logo_image = pygame.transform.scale(logo_image, (screen.get_width(), screen.get_height()))
		screen.blit(logo_image, (0, 0))
		main_menu()
		if running == False:
			break
		pygame.mouse.set_visible(True)
		if finished == True:
			update_dictionary()
			print_dictionary_in_file()
			running = True
			finished = False
			lives = 5
			score_value = 0
			time_left_value = 0
			current_level = 1
			target_group.empty()
		elif early_exit == True:
			update_dictionary()
			print_dictionary_in_file()
			early_exit = False
			running = True
			lives = 5
			time_left_value = 0
			current_level = 1
			score_value = 0
			target_group.empty()
		elif inter_level_quit == True:
			update_dictionary()
			print_dictionary_in_file()
			inter_level_quit = False
			running = True
			lives = 5
			time_left_value = 0
			current_level = 1
			score_value = 0
			target_group.empty()

leaderboard_list = get_leaderboard_list().split()
get_leaderboard_dictionary()

main()

f.close()