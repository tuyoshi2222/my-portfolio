import pygame

# フォントの初期化は、メインのpygame.init()の後で行う必要があります。
# なので、ここではフォントサイズなどの定義だけにしておきます。
# または、assetsファイルをインポートする前に main ファイルで pygame.init() を実行するようにします。

def get_font_small():
    """小さなフォントオブジェクトを返します"""
    # None はデフォルトフォント, 24 はサイズ
    return pygame.font.Font(None, 24)

def get_font_large():
    """大きなフォントオブジェクトを返します"""
    return pygame.font.Font(None, 48)

# 他にも画像パスなどをここに定義できます
IMAGE_CASTLE_GATE = r"seikabutu2\image\Pixel-art-style-castle-gate3.jpg"
