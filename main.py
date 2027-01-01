
import pygame
import random
import sys
import re
import os
import math

pygame.init()
pygame.font.init()

# تنظیمات صفحه
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("my shop")
clock = pygame.time.Clock()

# رنگ‌ها
BG = (27, 35, 48)
PANEL = (43, 55, 72)
GREEN = (65, 190, 110)
RED = (220, 75, 75)
WHITE = (245, 245, 245)
YELLOW = (255, 210, 80)
ORANGE = (255, 140, 0)
BLUE = (75, 145, 220)
GRAY = (130, 140, 150)

# فونت فارسی
FONT_PATHS = [
    "/system/fonts/NotoNaskhArabic-Regular.ttf",
    "/system/fonts/NotoSansArabic-Regular.ttf",
    "/system/fonts/DroidSans.ttf"
]

font_path = None

for path in FONT_PATHS:
    try:
        pygame.font.Font(path, 24)
        font_path = path
        break
    except:
        continue

if font_path is None:
    print("فونت فارسی پیدا نشد!")
    pygame.quit()
    sys.exit()

font = pygame.font.Font(font_path, max(24, WIDTH // 28))
small_font = pygame.font.Font(font_path, max(20, WIDTH // 38))
big_font = pygame.font.Font(font_path, max(38, WIDTH // 16))

for f in (font, small_font, big_font):
    if hasattr(f, "set_script"):
        f.set_script("Arab")


# اصلاح جهت متن
def rtl_text(text):
    text = str(text)
    reversed_text = text[::-1]

    reversed_text = re.sub(
        r'[0-9۰-۹]+|[a-zA-Z]+',
        lambda match: match.group()[::-1],
        reversed_text
    )

    return reversed_text


# نمایش متن
def draw_text(text, x, y, color=WHITE, used_font=None):
    if used_font is None:
        used_font = font

    image = used_font.render(rtl_text(text), True, color)
    screen.blit(image, (x, y))


# نمایش موجودی در بالای سمت راست
def draw_balance():
    text = f"موجودی: {money} سکه"

    image = small_font.render(
        rtl_text(text), True, YELLOW
    )

    rect = image.get_rect(
        top=15,
        right=WIDTH - 15
    )

    screen.blit(image, rect)


# اطلاعات فروشگاه
shop_name = "بقالی"
money = 0

fruits = {
    "سیب": 50,
    "انجیر": 80,
    "موز": 120,
    "هندوانه": 160,
    "پرتقال": 200,
    "نارنگی": 240,
    "سیب زمینی": 140,
    "پیاز": 150
}

inventory = {
    "سیب": 5,
    "انجیر": 6,
    "موز": 7,
    "هندوانه": 8,
    "پرتقال": 9,
    "نارنگی": 10,
    "سیب زمینی": 11,
    "پیاز": 12
}

fruit_colors = [
    (230, 65, 65),
    (160, 90, 190),
    (245, 215, 65),
    (70, 180, 90),
    (245, 150, 45),
    (245, 175, 55),
    (190, 170, 125),
    (220, 220, 220)
]

message = "بٓــہ بٓــقــآڵــےٓ خٓــۅشٓ آٓمــدٓیــدٓ"
message_color = ORANGE

selected_fruit = None
current_page = "shop"
running = True

# وضعیت مشتری
customer_active = False
customer_x = 0
customer_y = HEIGHT - 150
customer_phase = "entering"
customer_item = None
customer_quantity = 0
customer_wait = 0

# زمان ورود خودکار مشتری
customer_spawn_timer = 0
CUSTOMER_SPAWN_DELAY = 180

button_height = max(55, HEIGHT // 12)


# نمایش پیام در بالای صفحه
def draw_top_message():
    image = font.render(
        rtl_text(message),
        True,
        message_color
    )

    rect = image.get_rect(
        center=(WIDTH // 2, 25)
    )

    screen.blit(image, rect)


# رسم دکمه
def draw_button(rect, text, color):
    pygame.draw.rect(
        screen, color, rect,
        border_radius=12
    )

    pygame.draw.rect(
        screen, WHITE, rect, 2,
        border_radius=12
    )

    image = small_font.render(
        rtl_text(text), True, WHITE
    )

    screen.blit(
        image,
        image.get_rect(center=rect.center)
    )


# رسم میوه
def draw_fruit(x, y, name, color):

    green = (75, 170, 85)
    dark_green = (45, 125, 65)
    white = (245, 240, 220)

    if name == "سیب":
        pygame.draw.circle(screen, color, (x - 7, y), 13)
        pygame.draw.circle(screen, color, (x + 7, y), 13)

        pygame.draw.polygon(screen, color, [
            (x - 18, y - 2),
            (x, y + 19),
            (x + 18, y - 2)
        ])

        pygame.draw.line(
            screen, dark_green,
            (x, y - 11), (x + 2, y - 22), 3
        )

        pygame.draw.ellipse(
            screen, green,
            (x + 1, y - 23, 12, 6)
        )

    elif name == "انجیر":
        pygame.draw.polygon(screen, color, [
            (x, y - 20),
            (x + 16, y - 5),
            (x + 12, y + 13),
            (x, y + 21),
            (x - 12, y + 13),
            (x - 16, y - 5)
        ])

        pygame.draw.line(
            screen, dark_green,
            (x, y - 19), (x, y - 25), 3
        )

    elif name == "موز":
        pygame.draw.polygon(screen, color, [
            (x - 19, y - 13),
            (x - 10, y - 19),
            (x + 2, y + 5),
            (x + 17, y + 12),
            (x + 11, y + 20),
            (x - 5, y + 13)
        ])

        pygame.draw.line(
            screen, white,
            (x - 13, y - 10), (x + 12, y + 12), 3
        )

        pygame.draw.circle(
            screen, dark_green,
            (x - 19, y - 13), 3
        )

    elif name == "هندوانه":
        pygame.draw.arc(
            screen, dark_green,
            (x - 22, y - 22, 44, 44),
            0, 3.14159, 5
        )

        pygame.draw.polygon(screen, green, [
            (x - 22, y),
            (x + 22, y),
            (x, y + 22)
        ])

        pygame.draw.polygon(screen, (235, 65, 75), [
            (x - 17, y),
            (x + 17, y),
            (x, y + 17)
        ])

        for dx, dy in [(-8, 5), (0, 10), (8, 5)]:
            pygame.draw.ellipse(
                screen, (45, 45, 50),
                (x + dx - 2, y + dy - 2, 4, 6)
            )

    elif name == "پرتقال":
        pygame.draw.circle(screen, color, (x, y), 18)

        pygame.draw.ellipse(
            screen, green, (x + 1, y - 23, 13, 7)
        )

        pygame.draw.circle(
            screen, dark_green, (x, y - 17), 3
        )

    elif name == "نارنگی":
        pygame.draw.circle(screen, color, (x, y), 17)

        pygame.draw.ellipse(
            screen, dark_green, (x - 5, y - 21, 12, 7)
        )

        pygame.draw.line(
            screen, dark_green,
            (x, y - 15), (x, y - 18), 3
        )

        pygame.draw.arc(
            screen, (255, 205, 100),
            (x - 10, y - 10, 20, 20),
            0, 3.14, 2
        )

    elif name == "سیب زمینی":
        pygame.draw.ellipse(
            screen, color,
            (x - 20, y - 13, 40, 27)
        )

        pygame.draw.circle(
            screen, dark_green, (x - 8, y - 3), 2
        )

        pygame.draw.circle(
            screen, dark_green, (x + 9, y + 5), 2
        )

        pygame.draw.circle(
            screen, dark_green, (x + 3, y - 7), 2
        )

    elif name == "پیاز":
        pygame.draw.polygon(screen, color, [
            (x, y - 21),
            (x + 17, y - 5),
            (x + 13, y + 12),
            (x, y + 20),
            (x - 13, y + 12),
            (x - 17, y - 5)
        ])

        pygame.draw.line(
            screen, dark_green,
            (x, y - 20), (x - 3, y - 28), 3
        )

        pygame.draw.arc(
            screen, white,
            (x - 10, y - 9, 20, 23),
            0, 3.14, 2
        )


# چیدمان محصولات
def get_layout():
    top_height = HEIGHT // 7
    cols = 2
    gap = 12

    card_width = (WIDTH - 3 * gap) // cols
    card_height = max(115, HEIGHT // 8)

    cards = []

    for i, name in enumerate(fruits):
        col = i % cols
        row = i // cols

        x = gap + col * (card_width + gap)
        y = top_height + row * (card_height + gap)

        cards.append((
            name,
            pygame.Rect(
                x, y, card_width, card_height
            )
        ))

    return cards


cards = get_layout()


# رسم فروشنده
def draw_seller(floor_y):
    x = 105
    y = floor_y + 5

    pygame.draw.circle(
        screen, (45, 28, 20), (x, y), 30
    )

    pygame.draw.circle(
        screen, (230, 180, 140), (x, y + 8), 24
    )

    pygame.draw.circle(
        screen, (25, 25, 25), (x - 9, y + 5), 3
    )

    pygame.draw.circle(
        screen, (25, 25, 25), (x + 9, y + 5), 3
    )

    pygame.draw.arc(
        screen, (120, 45, 35),
        (x - 10, y + 8, 20, 12),
        3.14, 6.28, 3
    )

    pygame.draw.rect(
        screen, (220, 165, 125),
        (x - 8, y + 28, 16, 15)
    )

    pygame.draw.rect(
        screen, (40, 80, 150),
        (x - 30, y + 40, 60, 75),
        border_radius=10
    )

    pygame.draw.line(
        screen, (230, 180, 140),
        (x - 25, y + 50),
        (x - 45, y + 85), 10
    )

    pygame.draw.line(
        screen, (230, 180, 140),
        (x + 25, y + 50),
        (x + 45, y + 85), 10
    )


# رسم مشتری
def draw_customer(x, head_y):
    y = head_y + 5

    skin = (230, 180, 140)
    hair = (55, 35, 25)
    shirt = (180, 65, 65)
    pants = (45, 55, 85)

    pygame.draw.circle(
        screen, hair, (x, y), 30
    )

    pygame.draw.circle(
        screen, skin, (x, y + 8), 24
    )

    pygame.draw.circle(
        screen, (20, 20, 20),
        (x - 9, y + 5), 3
    )

    pygame.draw.circle(
        screen, (20, 20, 20),
        (x + 9, y + 5), 3
    )

    pygame.draw.arc(
        screen, (120, 45, 35),
        (x - 9, y + 10, 18, 10),
        3.14, 6.28, 2
    )

    pygame.draw.rect(
        screen, skin,
        (x - 8, y + 28, 16, 15)
    )

    pygame.draw.rect(
        screen, shirt,
        (x - 28, y + 40, 56, 65),
        border_radius=10
    )

    pygame.draw.line(
        screen, skin,
        (x - 25, y + 50),
        (x - 38, y + 85), 10
    )

    pygame.draw.line(
        screen, skin,
        (x + 25, y + 50),
        (x + 38, y + 85), 10
    )

    pygame.draw.line(
        screen, pants,
        (x - 12, y + 100),
        (x - 17, y + 135), 12
    )

    pygame.draw.line(
        screen, pants,
        (x + 12, y + 100),
        (x + 17, y + 135), 12
    )


# شروع مشتری
def start_customer():
    global customer_active
    global customer_x, customer_y, customer_phase
    global customer_item, customer_quantity
    global current_page, message, message_color

    if customer_active:
        return

    available = [
        name for name in fruits
        if inventory[name] > 0
    ]

    if not available:
        message = "موجودی کالا تمام شده!"
        message_color = RED
        return

    customer_item = random.choice(available)

    customer_quantity = random.randint(
        1, min(3, inventory[customer_item])
    )

    customer_x = WIDTH + 50
    customer_y = HEIGHT - 150

    customer_phase = "entering"
    customer_active = True

    current_page = "shop"

    message = " ــــمٚشٚتٚری وٚارٚد شٚدــــ "
    message_color = (0, 150, 0)


# حرکت و خرید مشتری
def update_customer():
    global customer_x, customer_active
    global customer_phase, customer_wait
    global money, message, message_color

    if not customer_active:
        return

    if customer_phase == "entering":
        customer_x -= 5

        if customer_x <= 230:
            customer_x = 230
            customer_phase = "paying"

            price = fruits[customer_item]
            total = price * customer_quantity

            inventory[customer_item] -= customer_quantity
            money += total

            customer_wait = 90

            message = (
                f"ــــمٚشٛتٚڕٛےٚ {customer_quantity} عٚدٛدٚ "
                f"{customer_item} ــــخٚڕٛیٚدٛ"
            )

            message_color = YELLOW

    elif customer_phase == "paying":
        customer_wait -= 1

        if customer_wait <= 0:
            customer_phase = "leaving"

            message = "ــــمٚشٛتٚڕٛےٚ دٚڕٛ حٚاٛڵٚ خٚڕٛۅٚجٛ اٚسٛتٚــــ!"
            message_color = RED

    elif customer_phase == "leaving":
        customer_x -= 6

        if customer_x < -60:
            customer_active = False
            message = " ــــمٚشٚتٚری خٚارٛج شٚدــــ "
            message_color = RED


# پس زمینه داخلی مغازه
def draw_shop_background():
    screen.fill((230, 230, 225))

    # دیوار سبز
    pygame.draw.rect(
        screen, (100, 170, 100),
        (0, 0, WIDTH, int(HEIGHT * 0.46))
    )

    floor_y = int(HEIGHT * 0.46)

    # کف مغازه
    pygame.draw.rect(
        screen, (230, 230, 225),
        (0, floor_y, WIDTH, HEIGHT - floor_y)
    )

    # خطوط عمودی کاشی‌ها
    for x in range(0, WIDTH, 40):
        pygame.draw.line(
            screen, (190, 195, 195),
            (x, floor_y), (x, HEIGHT), 2
        )

    # خطوط افقی کاشی‌ها
    for y in range(floor_y + 10, HEIGHT, 30):
        pygame.draw.line(
            screen, (190, 195, 195),
            (0, y), (WIDTH, y), 2
        )

    # مرز کف و دیوار
    pygame.draw.rect(
        screen, (0, 110, 0),
        (0, floor_y, WIDTH, 2)
    )

    # فروشنده
    draw_seller(floor_y)

    # میز مشکی
    pygame.draw.rect(
        screen, (15, 15, 18),
        (30, floor_y + 30, 150, 45)
    )

    pygame.draw.line(
        screen, (180, 180, 190),
        (35, floor_y + 32),
        (175, floor_y + 32), 3
    )

    # پایه‌های میز
    pygame.draw.rect(
        screen, (25, 25, 30),
        (45, floor_y + 75, 15, 15)
    )

    pygame.draw.rect(
        screen, (25, 25, 30),
        (150, floor_y + 75, 15, 15)
    )

    # قفسه چوبی
    shelf_x = WIDTH - 190
    shelf_width = 180

    for y in [515, 590, 660]:
        pygame.draw.rect(
            screen, (110, 65, 30),
            (shelf_x, y, shelf_width, 12)
        )

    # پایه‌های عمودی قفسه
    pygame.draw.rect(
        screen, (80, 45, 20),
        (shelf_x - 5, 495, 8, 177)
    )

    pygame.draw.rect(
        screen, (80, 45, 20),
        (shelf_x + shelf_width - 3, 495, 8, 177)
    )

    # نمایش مشتری
    if customer_active:
        draw_customer(customer_x, customer_y)

    # نمایش موجودی در سمت راست
    draw_balance()

    # نمایش پیام مشتری
    draw_top_message()

    # دکمه خرید کالا
    buy_button = pygame.Rect(
        WIDTH - 230, HEIGHT - 90, 210, 65
    )

    draw_button(buy_button, "خرید کالا", GREEN)

    return buy_button


# رسم دکمه بازگشت
def draw_back_button():
    back_button = pygame.Rect(
        20, 20, 150, 60
    )

    draw_button(back_button, "بازگشت", RED)

    return back_button

#رسم صفحه محصولات
def draw_game():
    screen.fill(BG)

    pygame.draw.rect(
        screen, PANEL,
        (0, 0, WIDTH, HEIGHT // 7)
    )

    draw_text(shop_name, 15, 10, YELLOW, big_font)
    draw_balance()
    draw_top_message()

    for i, (name, rect) in enumerate(cards):

        pygame.draw.rect(
            screen, PANEL, rect,
            border_radius=12
        )

        border_color = (
            GREEN if selected_fruit == name else GRAY
        )

        pygame.draw.rect(
            screen, border_color,
            rect, 2, border_radius=12
        )

        draw_fruit(
            rect.x + 28,
            rect.y + 35,
            name,
            fruit_colors[i]
        )

        draw_text(
            name,
            rect.x + 55, rect.y + 8,
            WHITE, small_font
        )

        draw_text(
            f"قیمت: {fruits[name]} سکه",
            rect.x + 55, rect.y + 43,
            YELLOW, small_font
        )

        draw_text(
            f"موجودی: {inventory[name]} عدد",
            rect.x + 55, rect.y + 76,
            WHITE, small_font
        )

    y = HEIGHT - button_height - 18
    gap = 8
    width = (WIDTH - 4 * gap) // 3

    buttons = [
        ("خرید", GREEN),
        ("تازه سازی", (120, 110, 190)),
        ("خروج", RED)
    ]

    button_rects = []

    for i, (label, color) in enumerate(buttons):
        rect = pygame.Rect(
            gap + i * (width + gap),
            y,
            width,
            button_height
        )

        draw_button(rect, label, color)
        button_rects.append(rect)

    return button_rects


# خرید محصول توسط بازیکن
def buy_fruit():
    global money, message, message_color

    if selected_fruit is None:
        message = "ابتدا یک محصول انتخاب کنید!"
        message_color = YELLOW
        return

    price = fruits[selected_fruit]

    if money < price:
        message = "پول کافی ندارید!"
        message_color = RED
        return

    money -= price
    inventory[selected_fruit] += 1

    message = f"یک عدد {selected_fruit} خریداری شد!"
    message_color = YELLOW


# کلیک روی صفحه محصولات
def handle_click(position, button_rects):
    global selected_fruit, running, message, message_color

    for name, rect in cards:
        if rect.collidepoint(position):
            selected_fruit = name
            message = f"{name} انتخاب شد!"
            message_color = YELLOW
            return

    for i, rect in enumerate(button_rects):
        if rect.collidepoint(position):

            if i == 0:
                buy_fruit()

            elif i == 1:
                message = "فروشگاه به روز شد!"
                message_color = YELLOW

            elif i == 2:
                running = False

            return

# صفحه بارگذاری My Shop
loading_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "loading.png"
)

loading_image = pygame.image.load(loading_path).convert()

# حفظ نسبت تصویر و پوشاندن صفحه
img_width, img_height = loading_image.get_size()

scale = max(
    WIDTH / img_width,
    HEIGHT / img_height
)

new_width = int(img_width * scale)
new_height = int(img_height * scale)

loading_image = pygame.transform.smoothscale(
    loading_image,
    (new_width, new_height)
)

loading_rect = loading_image.get_rect(
    center=(WIDTH // 2, HEIGHT // 2)
)

loading_start = pygame.time.get_ticks()
loading_duration = 3000

loading_running = True

while loading_running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            loading_running = False
            running = False

    screen.fill((0, 0, 0))
    screen.blit(loading_image, loading_rect)

    elapsed = pygame.time.get_ticks() - loading_start

    # سه نقطه متحرک
    for i in range(3):

        phase = (elapsed / 250 + i * 0.9) % (2 * math.pi)

        pulse = (math.sin(phase) + 1) / 2

        radius = int(7 + pulse * 7)

        x = WIDTH // 2 + (i - 1) * 38
        y = int(HEIGHT * 0.72)

        pygame.draw.circle(
            screen,
            (255, 205, 65),
            (x, y),
            radius
        )

    pygame.display.flip()
    clock.tick(30)

    if elapsed >= loading_duration:
        loading_running = False
        
# حلقه اصلی بازی
while running:

    update_customer()

    # ورود خودکار مشتری
    if current_page == "shop" and not customer_active:

        customer_spawn_timer += 1

        if customer_spawn_timer >= CUSTOMER_SPAWN_DELAY:
            customer_spawn_timer = 0
            start_customer()

    button_rects = []
    back_button = None
    buy_button = None

    if current_page == "shop":
        buy_button = draw_shop_background()

    elif current_page == "products":
        button_rects = draw_game()
        back_button = draw_back_button()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if current_page == "shop":

                    if buy_button.collidepoint(event.pos):
                        current_page = "products"

                elif current_page == "products":

                    if back_button.collidepoint(event.pos):
                        current_page = "shop"

                    else:
                        handle_click(
                            event.pos,
                            button_rects
                        )

    pygame.display.flip()
    clock.tick(30)


pygame.quit()
sys.exit()
