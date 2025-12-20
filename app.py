import pygame
from pygame.locals import *
import time
import random

# 游戏状态常量
GAME_STATE_MENU = 0
GAME_STATE_PLAYING = 1
GAME_STATE_GAMEOVER = 2

# 我机
class HeroPlane(object):
    def __init__(self, screen):
        # 设置飞机默认的位置
        self.x = 230
        self.y = 550
        # 设置要显示内容的窗口
        self.screen = screen
        # 用来保存英雄飞机需要的图片名字
        self.imageName = "./feiji/hero.gif"
        # 根据名字生成飞机图片
        self.image = pygame.image.load(self.imageName)
        # 用来保存英雄飞机发射出的所有子弹
        self.bullet = []
        # 生命值
        self.life = 3
        # 爆炸效果用的如下属性
        self.hit = False  # 表示是否要爆炸
        self.bomb_list = []  # 用来存储爆炸时需要的图片
        self.__crate_images()  # 调用这个方法向bomb_list中添加图片
        self.image_num = 0  # 用来记录while True的次数,当次数达到一定值时才显示一张爆炸的图,然后清空,,当这个次数再次达到时,再显示下一个爆炸效果的图片
        self.image_index = 0  # 用来记录当前要显示的爆炸效果的图片的序号

    def __crate_images(self):
        self.bomb_list.append(pygame.image.load("./feiji/hero_blowup_n1.png"))
        self.bomb_list.append(pygame.image.load("./feiji/hero_blowup_n2.png"))
        self.bomb_list.append(pygame.image.load("./feiji/hero_blowup_n3.png"))
        self.bomb_list.append(pygame.image.load("./feiji/hero_blowup_n4.png"))

    def bomb(self):
        self.hit = True

    def display(self):
        if self.hit:
            self.screen.blit(self.bomb_list[self.image_index], (self.x, self.y))
            self.image_num += 1
            if self.image_num == 7:
                self.image_num = 0
                self.image_index += 1
            if self.image_index > 3:
                self.hit = False
                self.image_index = 0
                self.life -= 1
                # 重置飞机位置
                self.x = 230
                self.y = 550
        else:
            self.screen.blit(self.image, (self.x, self.y))
        # 用来存放需要删除的对象信息
        needDelItemList = []
        for b in self.bullet:
            b.display()
            b.move()
            if b.judge():
                needDelItemList.append(b)
        # 删除self.bulletL中需要删除的对象
        for i in needDelItemList:
            self.bullet.remove(i)

    def moveLeft(self):
        self.x -= 10
        if self.x < 0:
            self.x = 0

    def moveRight(self):
        self.x += 10
        if self.x > 480 - 100:
            self.x = 480 - 100

    def sheBullet(self):
        newBullet = Bullet(self.x, self.y, self.screen)
        self.bullet.append(newBullet)

# 子弹
class Bullet(object):
    def __init__(self, x, y, screen):
        self.x = x + 40
        self.y = y - 20
        self.screen = screen
        self.image = pygame.image.load("./feiji/bullet-3.gif")

    def move(self):
        self.y -= 20

    def display(self):
        self.screen.blit(self.image, (self.x, self.y))

    # 判断子弹是否越界
    def judge(self):
        if self.y < 0:
            return True
        return False

# 敌机
class EnemyPlane(object):

    def __init__(self, screen, enemy_type=0):
        # 设置飞机默认的位置
        self.x = random.randint(0, 480 - 50)
        self.y = 0
        # 设置要显示内容的窗口
        self.screen = screen
        # 敌机类型
        self.enemy_type = enemy_type
        # 生命值
        self.life = 1 + enemy_type  # 不同类型敌机生命值不同
        # 分数
        self.score = 10 + enemy_type * 20
        # 速度
        self.speed = 2 + enemy_type
        # 初始化敌机图片
        if enemy_type == 0:
            self.imageName = "./feiji/enemy-1.gif"
        elif enemy_type == 1:
            self.imageName = "./feiji/enemy1.png"
        else:
            self.imageName = "./feiji/enemy2.png"
        self.image = pygame.image.load(self.imageName)
        # 用来存储敌人飞机发射的所有子弹
        self.bulletList = []
        self.direction = "right"
        # 爆炸效果
        self.hit = False
        self.bomb_list = []
        self.__crate_bomb_images()
        self.image_num = 0
        self.image_index = 0

    def __crate_bomb_images(self):
        if self.enemy_type == 0:
            self.bomb_list.append(pygame.image.load("./feiji/enemy0_down1.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy0_down2.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy0_down3.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy0_down4.png"))
        elif self.enemy_type == 1:
            self.bomb_list.append(pygame.image.load("./feiji/enemy1_down1.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy1_down2.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy1_down3.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy1_down4.png"))
        else:
            self.bomb_list.append(pygame.image.load("./feiji/enemy2_down1.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy2_down2.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy2_down3.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy2_down4.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy2_down5.png"))
            self.bomb_list.append(pygame.image.load("./feiji/enemy2_down6.png"))

    def display(self):
        if self.hit:
            self.screen.blit(self.bomb_list[self.image_index], (self.x, self.y))
            self.image_num += 1
            if self.image_num == 7:
                self.image_num = 0
                self.image_index += 1
        else:
            self.screen.blit(self.image, (self.x, self.y))
        # 存储待删除的子弹
        needDelItemList = []
        for b in self.bulletList:
            b.display()
            b.move()
            if b.judge():
                needDelItemList.append(b)
        # 删除self.bulletL中需要删除的对象
        for i in needDelItemList:
            self.bulletList.remove(i)

    def move(self):
        self.y += self.speed
        if self.direction == "right":
            self.x += 2
        elif self.direction == "left":
            self.x -= 2
        if self.x > 480 - 50:
            self.direction = "left"
        elif self.x < 0:
            self.direction = "right"

    # 敌机发射子弹
    def shot(self):
        random_num = random.randint(1, 100)
        if random_num == 10 or random_num == 20:
            EnemyNewBullet = EnemyBullet(self.x, self.y, self.screen, self.enemy_type)
            self.bulletList.append(EnemyNewBullet)

# 敌机子弹
class EnemyBullet(object):
    def __init__(self, x, y, screen, enemy_type=0):
        self.x = x + 22
        self.y = y + 40
        self.screen = screen
        self.enemy_type = enemy_type
        self.speed = 5 + enemy_type * 2
        if enemy_type == 0:
            self.image = pygame.image.load("./feiji/bullet1.png")
        else:
            self.image = pygame.image.load("./feiji/bullet2.png")

    # 移动子弹
    def move(self):
        self.y += self.speed

    # 显示子弹
    def display(self):
        self.screen.blit(self.image, (self.x, self.y))

    # 判断子弹是否越界
    def judge(self):
        if self.y > 650:
            return True
        return False

# 键盘监听
def key_control(plane, game_state):
    # 获取事件，比如按键等
    for event in pygame.event.get():
        # 判断是否是点击了退出按钮
        if event.type == QUIT:
            exit()
        # 判断是否是按下了键
        elif event.type == KEYDOWN:
            if game_state == GAME_STATE_PLAYING:
                # 检测按键是否是a或者left
                if event.key == K_a or event.key == K_LEFT:
                    plane.moveLeft()
                # 检测按键是否是d或者right
                elif event.key == K_d or event.key == K_RIGHT:
                    plane.moveRight()
                # 检测按键是否是空格键
                elif event.key == K_SPACE:
                    plane.sheBullet()
                elif event.key == K_b:
                    plane.bomb()
    return game_state

# 碰撞检测
def check_collision(hero, enemies, score):
    # 英雄子弹 vs 敌机
    for bullet in hero.bullet:
        for enemy in enemies:
            if not enemy.hit and bullet.x > enemy.x and bullet.x < enemy.x + 50 and bullet.y > enemy.y and bullet.y < enemy.y + 50:
                enemy.life -= 1
                if enemy.life <= 0:
                    enemy.hit = True
                    score += enemy.score
                # 移除子弹
                if bullet in hero.bullet:
                    hero.bullet.remove(bullet)

    # 敌机子弹 vs 英雄
    for enemy in enemies:
        for bullet in enemy.bulletList:
            if not hero.hit and bullet.x > hero.x and bullet.x < hero.x + 100 and bullet.y > hero.y and bullet.y < hero.y + 124:
                hero.bomb()
                if bullet in enemy.bulletList:
                    enemy.bulletList.remove(bullet)

    # 英雄 vs 敌机
    for enemy in enemies:
        if not enemy.hit and not hero.hit and hero.x < enemy.x + 50 and hero.x + 100 > enemy.x and hero.y < enemy.y + 50 and hero.y + 124 > enemy.y:
            enemy.hit = True
            score += enemy.score
            hero.bomb()

    # 移除死亡的敌机
    enemies[:] = [e for e in enemies if not (e.hit and e.image_index >= len(e.bomb_list))]

    return score

# 显示分数和生命值
def show_info(screen, score, life):
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    life_text = font.render(f"Life: {life}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    screen.blit(life_text, (10, 50))

# 显示开始菜单
def show_start_menu(screen):
    screen.fill((0, 0, 0))
    font = pygame.font.Font(None, 48)
    title_text = font.render("Airplane Game", True, (255, 255, 255))
    start_text = font.render("Press SPACE to Start", True, (255, 255, 255))
    screen.blit(title_text, (480/2 - title_text.get_width()/2, 200))
    screen.blit(start_text, (480/2 - start_text.get_width()/2, 300))
    pygame.display.update()

    # 等待用户输入
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                exit()
            elif event.type == KEYDOWN:
                if event.key == K_SPACE:
                    return GAME_STATE_PLAYING

# 显示游戏结束界面
def show_game_over(screen, score):
    screen.fill((0, 0, 0))
    font = pygame.font.Font(None, 48)
    game_over_text = font.render("Game Over", True, (255, 255, 255))
    score_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
    restart_text = font.render("Press SPACE to Restart", True, (255, 255, 255))
    screen.blit(game_over_text, (480/2 - game_over_text.get_width()/2, 200))
    screen.blit(score_text, (480/2 - score_text.get_width()/2, 300))
    screen.blit(restart_text, (480/2 - restart_text.get_width()/2, 400))
    pygame.display.update()

    # 等待用户输入
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                exit()
            elif event.type == KEYDOWN:
                if event.key == K_SPACE:
                    return GAME_STATE_MENU


def main():
    # 初始化pygame
    pygame.init()
    # 创建一个游戏窗口
    screen = pygame.display.set_mode((480, 650), 0, 32)
    # 创建背景图片
    background = pygame.image.load("./feiji/background.png")
    # 游戏状态
    game_state = GAME_STATE_MENU
    # 分数
    score = 0
    # 敌机列表
    enemies = []
    # 敌机生成计时器
    enemy_timer = 0

    while True:
        if game_state == GAME_STATE_MENU:
            game_state = show_start_menu(screen)
            # 重置游戏
            score = 0
            hero = HeroPlane(screen)
            enemies.clear()
            enemy_timer = 0
        elif game_state == GAME_STATE_PLAYING:
            # 将图片放到屏幕上
            screen.blit(background, (0, 0))
            # 显示我的飞机到屏幕
            hero.display()
            # 显示敌机到屏幕
            for enemy in enemies:
                enemy.display()
                enemy.move()
                enemy.shot()
            # 生成敌机
            enemy_timer += 1
            if enemy_timer % 60 == 0:
                enemy_type = random.randint(0, 2)
                new_enemy = EnemyPlane(screen, enemy_type)
                enemies.append(new_enemy)
            # 监听键盘，控制我机
            game_state = key_control(hero, game_state)
            # 碰撞检测
            score = check_collision(hero, enemies, score)
            # 显示分数和生命值
            show_info(screen, score, hero.life)
            # 更新显示
            pygame.display.update()
            # 检查游戏结束
            if hero.life <= 0:
                game_state = GAME_STATE_GAMEOVER
            # 延迟
            time.sleep(0.08)
        elif game_state == GAME_STATE_GAMEOVER:
            game_state = show_game_over(screen, score)
    pass


if __name__ == '__main__':
    main()