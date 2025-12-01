import pygame
import sys
import random
import math # เพิ่มสำหรับวาดดาว

# --- ตั้งค่าเริ่มต้น ---
pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("เกมเซียนมุกเสี่ยว 20 ด่าน (ฉบับสมบูรณ์)")

# --- สี (Colors) ---
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BG_COLOR = (255, 240, 245)      # ชมพูอ่อน
THEME_COLOR = (255, 105, 180)   # ชมพูเข้ม (Hot Pink)
BTN_COLOR = (100, 149, 237)     # ฟ้า Cornflower
HOVER_COLOR = (65, 105, 225)    # น้ำเงิน Royal
SUCCESS_COLOR = (46, 139, 87)   # เขียว Sea Green
STAR_COLOR_FILL = (255, 215, 0) # ทอง Gold (สำหรับเติมสีดาว)
STAR_COLOR_BORDER = (180, 150, 0) # ขอบดาว

# --- โหลดฟอนต์ (เน้น font.ttf, สำรองด้วย Leelawadee UI ที่ดีกว่า Tahoma) ---
# *** สำคัญ: ถ้าอยากให้สระ/วรรณยุกต์ไม่ทับกันจริงๆ ควรหาไฟล์ font.ttf มาใส่ในโฟลเดอร์ ***
try:
    font_path = 'font.ttf' 
    font_xl = pygame.font.Font(font_path, 80)
    font_lg = pygame.font.Font(font_path, 50)
    font_md = pygame.font.Font(font_path, 35)
    font_sm = pygame.font.Font(font_path, 24)
    print("SUCCESS: โหลดฟอนต์ font.ttf สำเร็จ (จะช่วยแก้ปัญหาวรรณยุกต์ทับกันได้ดี)")
except:
    # Fallback กรณีไม่มีไฟล์ font.ttf
    # Leelawadee UI มักจะแสดงภาษาไทยได้ดีกว่า Tahoma ในบางกรณี
    print("WARNING: ไม่พบไฟล์ font.ttf! โปรแกรมจะใช้ SysFont('Leelawadee UI') แทน อาจมีปัญหาวรรณยุกต์ทับกัน")
    font_xl = pygame.font.SysFont('leelawadeeui', 80)
    font_lg = pygame.font.SysFont('leelawadeeui', 50)
    font_md = pygame.font.SysFont('leelawadeeui', 35)
    font_sm = pygame.font.SysFont('leelawadeeui', 24)


# --- ฐานข้อมูลมุกเสี่ยว (30+ ข้อ) ---
# ... (ส่วนนี้ยังคงเหมือนเดิม ไม่ได้เอามาวางซ้ำเพื่อประหยัดพื้นที่)
DATABASE = [
    # ข้อ 1-30+ จากโค้ดเดิม
    {"q": "เบื่อแล้วหน้าฝน...", "c": ["อยากหน้ามน", "อยากหน้าใส", "อยากสนหน้าเธอ", "อยากเป็นคนที่ถูกรัก"], "a": 2},
    {"q": "กาแฟเรียกคอฟฟี่...", "c": ["แล้วพี่เรียกน้องได้ไหม", "แฟนเราชื่ออะไร", "เรียกที่รักได้ป่าว", "ขอกินฟรีได้ป่าว"], "a": 1},
    {"q": "ทอดหมูต้องใช้น้ำมัน...", "c": ["ทอดทิ้งกันทำไม", "แต่ทอดสะพานต้องใช้อะไร", "ทอดสายตาให้ใคร", "ทอดรักให้เธอ"], "a": 3},
    {"q": "ยืนคนเดียวมันเหงา...", "c": ["มายืนข้างเราไหม", "ไปนั่งก็ได้", "กลับบ้านไปนอน", "ยืนนานปวดขา"], "a": 0},
    {"q": "เธอไม่ใช่แม่นาค...", "c": ["แต่ทำไมน่ารัก", "แต่ทำไมดึงดูดใจ", "แต่ทำไมเรารักมาก", "แต่ทำไมห้อยหัว"], "a": 2},
    {"q": "กลางคืนมีเงา...", "c": ["กลางใจเรามีเธอ", "กลางวันมีแดด", "กลางเดือนมีตังค์", "กลางวงมีเหล้า"], "a": 0},
    {"q": "ติดไฟแดงก็แค่จอด...", "c": ["ติดใจเธอตลอดให้ทำไง", "ติดไฟเขียวก็ไป", "ติดเธอหนึบหนับ", "ติดเงินเพื่อนไว้ก่อน"], "a": 0},
    {"q": "กินก๋วยเตี๋ยวต้องปรุง...", "c": ["กินเราต้องเป่า", "อยากมีแฟนต้องปรุงใจ", "แต่ถ้าอยากได้แฟนพุง ต้องคบเรา", "กินข้าวต้องจาน"], "a": 2},
    {"q": "หมอที่เก่งที่สุด...", "c": ["หมอรักเธอ (หมดรักเธอ)", "หมอปลา", "หมอชิต", "หมอไม่รับเย็บ"], "a": 0},
    {"q": "รังแคยังมีผม...", "c": ["แล้วเธอมีใคร", "แล้วผมมีคุณ", "แล้วคุณมีใคร", "แล้วใครมีผม"], "a": 2},
    {"q": "ทะเลเรียกว่า SEA...", "c": ["ช่วงนี้เรียกว่าโสด", "แฟนพี่เรียกว่าเธอ", "รักนะคนดี", "ช่วงเวลาดีๆเรียกว่าเธอ"], "a": 3},
    {"q": "เลิกงานให้กลับบ้าน...", "c": ["เลิกกับเขาให้กลับมาหาพี่", "เลิกกันเถอะ", "เลิกงานแล้วไปไหน", "เลิกงานแล้วนอน"], "a": 0},
    {"q": "มองหน้าอยากมีเรื่อง...", "c": ["หรืออยากมีลูก", "หรืออยากมีเรา", "หรืออยากมีรัก", "หรืออยากมีตังค์"], "a": 1},
    {"q": "แดดแรงทำให้หน้าดำ...", "c": ["แต่เธอทำหน้าแดง", "แต่เจอเธอทำให้หน้าแดง", "แต่ทาครีมก็หาย", "แต่มองเธอแล้วหน้ามืด"], "a": 1},
    {"q": "อยากกินเบอร์เกอร์...", "c": ["ต้องไปที่ร้าน", "ต้องเปิดแอพสั่ง", "ต้องรอเธอเลี้ยง", "ต้องไปที่ไหน (ข้างๆเธอ)"], "a": 3},
    {"q": "ไม่ได้ตั้งใจเรียน...", "c": ["แต่ตั้งใจรัก", "แต่ตั้งใจรวย", "แต่ตั้งใจนอน", "แต่ตั้งใจลอก"], "a": 0},
    {"q": "อังกฤษรักเมืองผู้ดี...", "c": ["ไทยรักสงบ", "เกาหลีรักโอปป้า", "แต่พี่นี้รักน้องเสมอ", "จีนรักอั๊วป่าว"], "a": 2},
    {"q": "งูขี่เครื่องบิน...", "c": ["งูถูกงูกัด", "งูบนเครื่อง", "งูรัด", "สเน็ค (Snake) ออน เพลน"], "a": 3},
    {"q": "ช่วงนี้ดูแลตัวเองด้วยนะ...", "c": ["ไม่อยากให้เป็นไข้", "ไม่อยากให้เป็นอะไร", "ไม่อยากให้เป็นของใคร", "อยากให้เป็นห่วง"], "a": 2},
    {"q": "ยาสีฟันต้องคอลเกต...", "c": ["แต่ถ้าอยากมีคนพิเศษต้องคอลมี", "ต้องใกล้ชิด", "ต้องแปรงฟัน", "ต้องบีบตูด"], "a": 0},
    {"q": "1+1 ได้ 2...", "c": ["แต่ฉันบวกเธอได้รัก", "ได้ 3", "ได้ใจ", "ได้เสมอ"], "a": 0},
    {"q": "แมวชอบปลา...", "c": ["หมาชอบกระดูก", "เราชอบเธอ", "เธอชอบเขา", "เขาชอบกัน"], "a": 1},
    {"q": "เดินดีๆ นะ...", "c": ["ระวังสะดุดรักเรา", "ระวังหกล้ม", "ระวังรถชน", "ระวังตกท่อ"], "a": 0},
    {"q": "หนาวมั้ย...", "c": ["ไปห่มผ้า", "มาผิงไฟ", "มาอยู่ในใจเราดิอุ่น", "เปิดแอร์เบาๆ"], "a": 2},
    {"q": "ชอบกดไลค์...", "c": ["หรือชอบกดเลิฟ", "ใช่ไหม", "ให้ใคร", "หรือชอบคนร้ายๆ"], "a": 0},
    {"q": "เป็นไข้ให้ไปหาหมอ...", "c": ["เป็นบ้าให้ไปหลังคาแดง", "เป็นห่วงให้โทรหา", "เป็นได้แค่พี่น้อง", "เป็นอะไรมากปะ"], "a": 1},
    {"q": "ที่บ้านไม่มีเก้าอี้...", "c": ["ขอนั่งในใจได้ป่าว", "ขอนั่งตัก", "นั่งพื้นดิ", "ยืนเอา"], "a": 0},
    {"q": "ฝนตกให้เก็บผ้า...", "c": ["ถ้าอยู่กับซ่าให้เก็บทรง", "ถ้าเขาไม่เห็นค่าให้เก็บรักคืนมา", "น้ำท่วม", "เปียกหมดแล้ว"], "a": 1},
    {"q": "อ่านหนังสือต้องเปิดหน้า...", "c": ["อยากเป็นภรรยาต้องเปิดใจ", "เปิดไฟด้วย", "เปิดพัดลม", "เปิดประตู"], "a": 0},
    {"q": "กุหลาบไร้หนาม...", "c": ["มะขามไร้ข้อ", "หญิงไทยไร้ดั้ง", "คนสวยไร้แฟน (อย่างเธอ)", "ผู้ชายไร้น้ำยา"], "a": 2},
]


# --- คลาสปุ่ม (Button) ---
class Button:
    def __init__(self, text, x, y, w, h, color, action=None, param=None, font_size="md"):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color
        self.action = action
        self.param = param
        self.hovered = False
        self.font_size = font_size

    def draw(self, surface):
        color = HOVER_COLOR if self.hovered else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        pygame.draw.rect(surface, WHITE, self.rect, width=2, border_radius=12) # ขอบขาว

        f = font_md
        if self.font_size == "sm": f = font_sm
        elif self.font_size == "lg": f = font_lg
        elif self.font_size == "xl": f = font_xl

        text_surf = f.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def check_hover(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def click(self):
        if self.hovered and self.action:
            if self.param is not None:
                self.action(self.param)
            else:
                self.action()

# --- ระบบจัดการเกม (Game Manager) ---
class Game:
    def __init__(self):
        self.state = "MENU" # MENU, LEVEL_SELECT, PLAYING, RESULT
        self.current_level = 1
        self.score = 0
        self.q_index = 0
        self.questions = []
        self.buttons = []
        self.stars_earned = {} # เก็บดาวของแต่ละด่าน {1: 3, 2: 2, ...}
        
        self.setup_menu()

    def setup_menu(self):
        self.state = "MENU"
        self.buttons = [
            Button("เริ่มเกม (เลือกด่าน)", WIDTH//2 - 200, 300, 400, 90, THEME_COLOR, self.go_to_level_select, font_size="lg"),
            Button("ออกจากเกม", WIDTH//2 - 200, 420, 400, 90, (100, 100, 100), sys.exit, font_size="lg")
        ]

    def go_to_level_select(self):
        self.state = "LEVEL_SELECT"
        self.buttons = []
        
        start_x = 100
        start_y = 150
        gap_x = 170
        gap_y = 100

        for i in range(1, 21):
            row = (i - 1) // 5
            col = (i - 1) % 5
            
            x = start_x + (col * gap_x)
            y = start_y + (row * gap_y)
            
            stars = self.stars_earned.get(i, 0)
            color = SUCCESS_COLOR if stars > 0 else BTN_COLOR
            text = f"ด่าน {i}"
            
            self.buttons.append(Button(text, x, y, 150, 80, color, self.start_game, i, font_size="sm"))

        self.buttons.append(Button("กลับเมนู", 50, 50, 120, 50, (100, 100, 100), self.setup_menu, font_size="sm"))

    def start_game(self, level):
        self.current_level = level
        self.score = 0
        self.q_index = 0
        
        num_q = 5
        if level > 15: num_q = 15
        elif level > 5: num_q = 10
        
        safe_k = min(num_q, len(DATABASE))
        raw_qs = random.sample(DATABASE, k=safe_k)
        
        self.questions = raw_qs
        self.state = "PLAYING"
        self.setup_question_ui()

    def setup_question_ui(self):
        if self.q_index >= len(self.questions):
            self.show_result()
            return

        current_q = self.questions[self.q_index]
        self.buttons = []
        
        y_pos = 250
        options = current_q["c"]
        for i, choice_text in enumerate(options):
            is_correct = (i == current_q["a"])
            self.buttons.append(Button(choice_text, 100, y_pos, 800, 80, BTN_COLOR, self.answer, is_correct, font_size="md"))
            y_pos += 100

    def answer(self, is_correct):
        if is_correct:
            self.score += 1
        self.q_index += 1
        self.setup_question_ui()

    def show_result(self):
        self.state = "RESULT"
        total = len(self.questions)
        percent = (self.score / total) * 100
        
        stars = 1
        if percent >= 80: stars = 3
        elif percent >= 50: stars = 2
        
        old_stars = self.stars_earned.get(self.current_level, 0)
        if stars > old_stars:
            self.stars_earned[self.current_level] = stars

        self.buttons = [
            Button("กลับหน้าเลือกด่าน", WIDTH//2 - 150, 500, 300, 80, THEME_COLOR, self.go_to_level_select, font_size="md")
        ]
        
        if self.current_level < 20:
             self.buttons.append(Button("ด่านต่อไป >", WIDTH - 250, 600, 200, 60, SUCCESS_COLOR, self.start_game, self.current_level + 1, font_size="sm"))

    def draw_star_shape(self, surface, center_x, center_y, outer_radius, inner_radius, color, border_color):
        # แก้ปัญหาที่ 2: วาดดาว 5 แฉกด้วยโค้ด Pygame โดยตรง
        points = []
        for i in range(5):
            # Outer points
            angle = math.pi / 2 - (i * 2 * math.pi / 5)
            x_outer = center_x + outer_radius * math.cos(angle)
            y_outer = center_y - outer_radius * math.sin(angle)
            points.append((x_outer, y_outer))

            # Inner points
            angle = math.pi / 2 - ((i * 2 + 1) * math.pi / 5)
            x_inner = center_x + inner_radius * math.cos(angle)
            y_inner = center_y - inner_radius * math.sin(angle)
            points.append((x_inner, y_inner))

        pygame.draw.polygon(surface, color, points)
        pygame.draw.polygon(surface, border_color, points, 2) # วาดขอบ

    def draw(self):
        screen.fill(BG_COLOR)
        
        if self.state == "MENU":
            title = font_xl.render("เซียนมุกเสี่ยว", True, THEME_COLOR)
            sub = font_md.render("เกมทายคำจีบสาว 20 ด่าน", True, BLACK)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
            screen.blit(sub, (WIDTH//2 - sub.get_width()//2, 200))

        elif self.state == "LEVEL_SELECT":
            title = font_lg.render("เลือกด่านความเสี่ยว", True, BLACK)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))
            
            # วาดดาวบนปุ่มด่านที่เล่นผ่านแล้ว
            for btn in self.buttons:
                level = btn.param
                if isinstance(level, int) and level in self.stars_earned:
                    stars = self.stars_earned[level]
                    for s in range(stars):
                        # วาดดาว 5 แฉกเล็กๆ
                        self.draw_star_shape(screen, btn.rect.left + 25 + (s * 25), btn.rect.center[1], 10, 5, STAR_COLOR_FILL, STAR_COLOR_BORDER)

        elif self.state == "PLAYING":
            q_text = self.questions[self.q_index]["q"]
            
            # กล่องคำถาม
            pygame.draw.rect(screen, WHITE, (50, 50, 900, 150), border_radius=20)
            pygame.draw.rect(screen, THEME_COLOR, (50, 50, 900, 150), width=4, border_radius=20)
            
            t_surf = font_lg.render(q_text, True, BLACK)
            screen.blit(t_surf, (WIDTH//2 - t_surf.get_width()//2, 100))
            
            # เลขข้อ
            status = font_sm.render(f"ด่านที่ {self.current_level} | ข้อที่ {self.q_index + 1}/{len(self.questions)}", True, BLACK)
            screen.blit(status, (50, 20))

        elif self.state == "RESULT":
            total = len(self.questions)
            stars = 0
            percent = (self.score / total) * 100
            if percent >= 80: stars = 3
            elif percent >= 50: stars = 2
            else: stars = 1
            
            # ข้อความผลลัพธ์
            t1 = font_xl.render("จบเกม!", True, BLACK)
            t2 = font_lg.render(f"คะแนน: {self.score} / {total}", True, THEME_COLOR)
            screen.blit(t1, (WIDTH//2 - t1.get_width()//2, 150))
            screen.blit(t2, (WIDTH//2 - t2.get_width()//2, 250))
            
            # วาดดาวที่ได้รับ (ใช้ฟังก์ชัน draw_star_shape ที่สร้างขึ้น)
            star_spacing = 60 # ระยะห่างระหว่างดาว
            start_x_stars = WIDTH // 2 - (stars - 1) * star_spacing // 2
            for s in range(stars):
                self.draw_star_shape(screen, start_x_stars + (s * star_spacing), 380, 25, 12, STAR_COLOR_FILL, STAR_COLOR_BORDER)
            
            # คำแซว
            comments = ["ต้องฝึกจีบใหม่นะ", "เสี่ยวใช้ได้!", "เทพเจ้าแห่งความรัก!"]
            c_text = font_md.render(comments[stars-1], True, (100,100,100))
            screen.blit(c_text, (WIDTH//2 - c_text.get_width()//2, 450))

        # วาดปุ่มทั้งหมด
        for btn in self.buttons:
            btn.check_hover(pygame.mouse.get_pos())
            btn.draw(screen)

    def event_handler(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for btn in self.buttons:
                    btn.click()

# --- Loop หลักของเกม ---
game = Game()
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        game.event_handler(event)

    game.draw()
    pygame.display.flip()
    clock.tick(60)