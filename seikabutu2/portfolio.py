import sys
import pygame
from pygame.locals import *
import pickle

class Game:
    def __init__(self):
        pygame.init()
        # 画面サイズ
        self.screen = pygame.display.set_mode((1536, 864))
        pygame.display.set_caption("Frame Layout Example (Simple)")
        
        # 色(なくてもいい)
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.RED = (255, 0, 0)

        #  (画像読み込み)
        self.image1_img = pygame.image.load("seikabutu2/image/Pixel-art-style-castle-gate3.jpg")
        self.title_start_img = pygame.image.load("seikabutu2/image/はじめから.png")#スタート画面のはじめからの画像
        self.title_save_img = pygame.image.load("seikabutu2\image\続きから.png")#スタート画面のつづきからの画像
        self.title_save2_img = pygame.image.load("seikabutu2\image\セーブ.png")
        self.title_end_img = pygame.image.load("seikabutu2\image\終了.png")

        self.title_option_img = pygame.image.load("seikabutu2\image\設定.png")#スタート画面の設定の画像
        self.image2_img = pygame.image.load("seikabutu2\image\gahag-0007706759.png")
        self.image2_img = pygame.transform.scale(self.image2_img, (1536, 864))#（ゲームの背景）スクリーンと画像の大きさを合わせている。
        self.player_img = pygame.image.load("seikabutu2\image\character_monster_jackolantern_orange.png")#プレイヤー画像
        self.player_img = pygame.transform.scale(self.player_img, (100,100))#スクリーンと画像の大きさを合わせている。

        self.save_img = pygame.image.load("seikabutu2\image\save.png")#セーブ画像
        self.save_img = pygame.transform.scale(self.save_img, (100,100))#スクリーンと画像の大きさを合わせている。

        # キャラクターが移動するスピード（1フレームに何ピクセル動くか）
        self.player_speed = 10
        # キャラクターの初期位置（画面の真ん中あたりに設定）
        self.player_x = 400
        self.player_y = 300
        # ゲームの動きの滑らかさを管理する時計（FPS）の設定
        self.clock = pygame.time.Clock()


        
        # フレーム定義 
        center_x = 1536 // 2
        f1_w, f1_h = 1000, 250
        btn_w, btn_h = 420, 60
        self.frame1_rect = pygame.Rect(center_x - f1_w//2, 80, f1_w, f1_h)
        self.frame2_rect = pygame.Rect(center_x - btn_w//2, 480, btn_w, btn_h) # スタート画面のはじめから
        self.frame3_rect = pygame.Rect(center_x - btn_w//2, 560, btn_w, btn_h) # スタート画面の続きから
        self.frame4_rect = pygame.Rect(center_x - btn_w//2, 640, btn_w, btn_h) # スタート画面の設定

        self.frame5_rect = pygame.Rect(1300, 80, 120, 100)#ゲームページにある右上の小さいメニューを開くやつ
        self.frame6_rect = pygame.Rect(100, 520, 180, 45) #セリフの上のキャラクター名
        self.frame7_rect = pygame.Rect(100, 565, 1336, 250)#キャラクターのセリフ

        list2_w, list2_h = 1200, 150
        self.frame8_rect = pygame.Rect(center_x - list2_w//2, 80, list2_w, list2_h)#選択肢1
        self.frame9_rect = pygame.Rect(center_x - list2_w//2, 260, list2_w, list2_h)#選択肢2

        list3_w, list3_h = 1100, 150
        self.frame10_rect = pygame.Rect(center_x - list3_w//2, 150, list3_w, list3_h)#メニューのセーブ画面へ
        self.frame11_rect = pygame.Rect(center_x - list3_w//2, 350, list3_w, list3_h)#メニューの設定画面へ
        self.frame12_rect = pygame.Rect(center_x - list3_w//2, 550, list3_w, list3_h)#メニューの終了画面

        list4_w, list4_h = 1300, 180
        self.frame13_rect = pygame.Rect(center_x - list4_w//2, 60, list4_w, list4_h)#セーブデータ1
        self.frame14_rect = pygame.Rect(center_x - list4_w//2, 260, list4_w, list4_h)#セーブデータ2
        self.frame15_rect = pygame.Rect(center_x - list4_w//2, 460, list4_w, list4_h)#セーブデータ3
        self.frame16_rect = pygame.Rect(center_x - list4_w//2, 660, list4_w, list4_h)#セーブデータ4

        self.frame17_rect = pygame.Rect(1380, 780, 120, 50) 

        # ページの設定
        self.scene = self.start_page#ここを後のページ切り替えの時、違うのに置き換える
        
        
        #BGMや効果音の設定
        pygame.mixer.init()
        # BGMの読み込み
        pygame.mixer.music.load('seikabutu2\mp3\MusMus-BGM-163.mp3')
        pygame.mixer.music.play(-1) #ループ再生
        self.click_sound1 = pygame.mixer.Sound('seikabutu2\mp3\決定ボタンを押す4.mp3')

    def run(self):
        """メインのゲームループ"""
        while True:
            # 現在のシーン（関数）を実行
            self.scene()

    def start_page(self):
        # イベント処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()
            if event.type == MOUSEBUTTONDOWN:#マウスボタンが押されたとき
                if self.frame2_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        # ボタンが押されたら次のページメソッドへ切り替え
                        self.scene = self.game_page # game_pageへ

                if self.frame3_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        self.scene = self.load_page # load_pageへ

                if self.frame4_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        self.scene = self.option_page # option_pageへ

                                

         # 画像のロード
        self.title_start_img = pygame.transform.scale(self.title_start_img, self.frame2_rect.size)
        self.title_save_img = pygame.transform.scale(self.title_save_img, self.frame3_rect.size)
        self.title_option_img = pygame.transform.scale(self.title_option_img, self.frame4_rect.size)

        # ロードしたやつを描画
        self.screen.fill(self.BLACK)# 色(なくてもいい)
        self.screen.blit(self.image1_img, (0, 0)) # 背景描画、(0, 0)で画像の左上とスクリーンの左上の位置を一緒にする。
        self.screen.blit(self.title_start_img, self.frame2_rect) # ボタンをフレーム2に合わしてる。
        self.screen.blit(self.title_save_img, self.frame3_rect) # ボタンをフレーム3に合わしてる。
        self.screen.blit(self.title_option_img, self.frame4_rect) # ボタンをフレーム4に合わしてる。


        pygame.display.update()

    #メニュー
    def menu_page(self):

        # 次のページの処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()

            if event.type == KEYDOWN: # キーが押された瞬間
                if event.key == K_ESCAPE:#エスケープキー
                    self.click_sound1.play()# ボタンの効果音
                    self.scene = self.game_page  # game_pageメソッドに切り替える
                    pygame.event.clear()#これ以降にこのページに連続して、押された反応を残さない。（これがないとずっと押されっぱなしになる。）
    
            if event.type == MOUSEBUTTONDOWN:#マウスボタンが押されたとき
                        if self.frame10_rect.collidepoint(event.pos):
                                self.click_sound1.play()# ボタンの効果音
                                # ボタンが押されたら次のページメソッドへ切り替え
                                self.scene = self.save_page # save_pageへ

                        if self.frame11_rect.collidepoint(event.pos):
                                self.click_sound1.play()# ボタンの効果音
                                self.scene = self.start_page # 設定

                        if self.frame12_rect.collidepoint(event.pos):
                                self.click_sound1.play()# ボタンの効果音
                                pygame.quit()#終了
                                sys.exit()
         # 画像のロード
        self.title_save2_img = pygame.transform.scale(self.title_save2_img, self.frame10_rect.size)
        self.title_option_img = pygame.transform.scale(self.title_option_img, self.frame11_rect.size)
        self.title_end_img = pygame.transform.scale(self.title_end_img, self.frame12_rect.size)

        # ロードしたやつを描画
        self.screen.fill(self.BLACK)# 色(なくてもいい)
        self.screen.blit(self.image1_img, (0, 0)) # 背景描画、(0, 0)で画像の左上とスクリーンの左上の位置を一緒にする。
        self.screen.blit(self.title_save2_img, self.frame10_rect) # ボタンをフレーム2に合わしてる。
        self.screen.blit(self.title_option_img, self.frame11_rect) # ボタンをフレーム3に合わしてる。
        self.screen.blit(self.title_end_img, self.frame12_rect) # ボタンをフレーム4に合わしてる。


        pygame.display.update()   

    #セーブデータ画面[
    #セーブ
    def save_page(self):
        
        # 次のページの処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()
            if event.type == KEYDOWN: # キーが押された瞬間
                if event.key == K_ESCAPE:#エスケープキー
                    self.click_sound1.play()# ボタンの効果音
                    self.scene = self.menu_page  # menu_pageメソッドに切り替える
                    pygame.event.clear()#これ以降にこのページに連続して、押された反応を残さない。（これがないとずっと押されっぱなしになる。）

            if event.type == MOUSEBUTTONDOWN:#マウスボタンが押されたとき
                # 【修正：保存できる型だけを】　※今の保存方法だと画像等を保存できないため、以下のもの以外を除去してる。
                # 数値(int, float)、文字列(str)、辞書(dict)、リスト(list)、真偽値(bool)のみを抽出
                save_data = {
                    k: v for k, v in self.__dict__.items() 
                    if isinstance(v, (int, float, str, dict, list, bool))
                }           

                if self.frame13_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        self.save_object1(save_data)#データ保存

                if self.frame14_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        self.save_object2(save_data)#データ保存

                if self.frame15_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        self.save_object3(save_data)#データ保存

                if self.frame16_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        self.save_object4(save_data)#データ保存
                                

         # 画像のロード
        self.save1_img = pygame.transform.scale(self.save_img, self.frame13_rect.size)
        self.save2_img = pygame.transform.scale(self.save_img, self.frame14_rect.size)
        self.save3_img = pygame.transform.scale(self.save_img, self.frame15_rect.size)
        self.save4_img = pygame.transform.scale(self.save_img, self.frame16_rect.size)

        # ロードしたやつを描画
        self.screen.fill(self.BLACK)# 色(なくてもいい)
        self.screen.blit(self.image1_img, (0, 0)) # 背景描画、(0, 0)で画像の左上とスクリーンの左上の位置を一緒にする。
        self.screen.blit(self.save1_img, self.frame13_rect) # ボタンをフレームに合わしてる。
        self.screen.blit(self.save2_img, self.frame14_rect) # ボタンをフレームに合わしてる。
        self.screen.blit(self.save3_img, self.frame15_rect) # ボタンをフレームに合わしてる。
        self.screen.blit(self.save4_img, self.frame16_rect) # ボタンをフレームに合わしてる。

        # フォントの設定
        self.font = pygame.font.SysFont("msgothic", 40) # 日本語フォントとサイズ

        # 2. 文字の表示設定
        text_surface1 = self.font.render("セーブデータ 1", True, (255, 255, 255)) # 文字色：白
        text_surface2 = self.font.render("セーブデータ 2", True, (255, 255, 255)) # 文字色：白
        text_surface3 = self.font.render("セーブデータ 3", True, (255, 255, 255)) # 文字色：白
        text_surface4 = self.font.render("セーブデータ 4", True, (255, 255, 255)) # 文字色：白

        #フレームの中央に文字の位置
        text_rect1 = text_surface1.get_rect(center=self.frame13_rect.center)
        text_rect2 = text_surface2.get_rect(center=self.frame14_rect.center)
        text_rect3 = text_surface3.get_rect(center=self.frame15_rect.center)
        text_rect4 = text_surface4.get_rect(center=self.frame16_rect.center)
        self.screen.blit(text_surface1, text_rect1) # 文字を重ねる(上に)
        self.screen.blit(text_surface2, text_rect2) # 文字を重ねる
        self.screen.blit(text_surface3, text_rect3) # 文字を重ねる
        self.screen.blit(text_surface4, text_rect4) # 文字を重ねる

        pygame.display.update()   


        #ロード
    def load_page(self):
        # 次のページの処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()

            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.click_sound1.play()
                    self.scene = self.start_page
                    pygame.event.clear()  # これ以降の判定をクリア


            if event.type == MOUSEBUTTONDOWN:#マウスボタンが押されたとき
                if self.frame13_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        data = self.load_object1() # データを読み込む
                        if data:
                            self.__dict__.update(data) # 読み込んだ全データを自分に反映 #データのロード

                if self.frame14_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        data = self.load_object2() # データを読み込む
                        if data:
                            self.__dict__.update(data) # 読み込んだ全データを自分に反映 #データのロード

                if self.frame15_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        data = self.load_object3() # データを読み込む
                        if data:
                            self.__dict__.update(data) # 読み込んだ全データを自分に反映 #データのロード

                if self.frame16_rect.collidepoint(event.pos):
                        self.click_sound1.play()# ボタンの効果音
                        data = self.load_object4() # データを読み込む
                        if data:
                            self.__dict__.update(data) # 読み込んだ全データを自分に反映 #データのロード


         # 画像のロード
        self.save1_img = pygame.transform.scale(self.save_img, self.frame13_rect.size)
        self.save2_img = pygame.transform.scale(self.save_img, self.frame14_rect.size)
        self.save3_img = pygame.transform.scale(self.save_img, self.frame15_rect.size)
        self.save4_img = pygame.transform.scale(self.save_img, self.frame16_rect.size)

        # ロードしたやつを描画
        self.screen.fill(self.BLACK)# 色(なくてもいい)
        self.screen.blit(self.image1_img, (0, 0)) # 背景描画、(0, 0)で画像の左上とスクリーンの左上の位置を一緒にする。
        self.screen.blit(self.save1_img, self.frame13_rect) # ボタンをフレームに合わしてる。
        self.screen.blit(self.save2_img, self.frame14_rect) # ボタンをフレームに合わしてる。
        self.screen.blit(self.save3_img, self.frame15_rect) # ボタンをフレームに合わしてる。
        self.screen.blit(self.save4_img, self.frame16_rect) # ボタンをフレームに合わしてる。

        # フォントの設定
        self.font = pygame.font.SysFont("msgothic", 40) # 日本語フォントとサイズ

        # 2. 文字の表示設定
        text_surface1 = self.font.render("セーブデータ 1", True, (255, 255, 255)) # 文字色：白
        text_surface2 = self.font.render("セーブデータ 2", True, (255, 255, 255)) # 文字色：白
        text_surface3 = self.font.render("セーブデータ 3", True, (255, 255, 255)) # 文字色：白
        text_surface4 = self.font.render("セーブデータ 4", True, (255, 255, 255)) # 文字色：白

        #フレームの中央に文字の位置
        text_rect1 = text_surface1.get_rect(center=self.frame13_rect.center)
        text_rect2 = text_surface2.get_rect(center=self.frame14_rect.center)
        text_rect3 = text_surface3.get_rect(center=self.frame15_rect.center)
        text_rect4 = text_surface4.get_rect(center=self.frame16_rect.center)
        self.screen.blit(text_surface1, text_rect1) # 文字を重ねる(上に)ないと背景に埋もれる。
        self.screen.blit(text_surface2, text_rect2) # 文字を重ねる
        self.screen.blit(text_surface3, text_rect3) # 文字を重ねる
        self.screen.blit(text_surface4, text_rect4) # 文字を重ねる

        pygame.display.update()   


    #セーブデータ1　保存
    def save_object1(self,obj):
        with open("seikabutu2/save/save1.dat", "wb") as f:
            pickle.dump(obj, f)
    #セーブデータ2　保存
    def save_object2(self,obj):
        with open("seikabutu2/save/save2.dat", "wb") as f:
            pickle.dump(obj, f)  
    #セーブデータ3　保存
    def save_object3(self,obj):
        with open("seikabutu2/save/save3.dat", "wb") as f:
            pickle.dump(obj, f)  
    #セーブデータ4　保存
    def save_object4(self,obj):
        with open("seikabutu2/save/save4.dat", "wb") as f:
            pickle.dump(obj, f)


    #セーブデータ1　読み込み
    def load_object1(self):
        with open("seikabutu2\save\save1.dat", "rb") as f:
            return pickle.load(f)
    #セーブデータ2　読み込み
    def load_object2(self):
        with open("seikabutu2\save\save2.dat", "rb") as f:
            return pickle.load(f)  
    #セーブデータ3　読み込み
    def load_object3(self):
        with open("seikabutu2\save\save3.dat", "rb") as f:
            return pickle.load(f)
    #セーブデータ4　読み込み
    def load_object4(self):
        with open("seikabutu2\save\save4.dat", "rb") as f:
            return pickle.load(f)

    #設定
    def option_page(self):
        # 次のページの処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()

        self.screen.fill((50, 50, 50)) # 別の画面
        pygame.display.update()




    #ゲームページ
    def game_page(self):
        # 次のページの処理
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()

                
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.click_sound1.play()
                    self.scene = self.menu_page
                pygame.event.clear()  # これ以降の判定をクリア

        # キャラクターの移動処理 
        # フレームレートを設定
        self.clock.tick(10)
            # 押されているキーをすべて取得
        keys = pygame.key.get_pressed()#押され続けている間反応する。上記は一回だけ反応
            
        if keys[pygame.K_LEFT]:     # 左矢印キーが押されていたら
                self.player_x -= self.player_speed  # X座標を減らす（左に移動）
        if keys[pygame.K_RIGHT]:    # 右矢印キーが押されていたら
                self.player_x += self.player_speed  # X座標を増やす（右に移動）
        if keys[pygame.K_UP]:       # 上矢印キーが押されていたら
                self.player_y -= self.player_speed  # Y座標を減らす（上に移動）
        if keys[pygame.K_DOWN]:     # 下矢印キーが押されていたら
                self.player_y += self.player_speed  # Y座標を増やす（下に移動）



        #画像処理
        self.screen.fill(self.BLACK)# 色(なくてもいい)
        self.screen.blit(self.image2_img, (0, 0)) # 背景描画、(0, 0)で画像の左上とスクリーンの左上の位置を一緒にする。

        # キャラクターを描画（今のplayer_x, player_yの位置に）
        self.screen.blit(self.player_img, (self.player_x, self.player_y))
        # 画面を更新（これをしないと絵が変わらない）
        pygame.display.update()

if __name__ == "__main__":
    game = Game()
    game.run()
