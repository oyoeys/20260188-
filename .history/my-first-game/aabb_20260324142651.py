import pygame
import sys
from sprites import load_sprite  # sprites.py에서 이미지 불러오기 함수 임포트

# 1. Pygame 초기화 및 화면 설정
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("스프라이트 AABB 및 원형 충돌")
clock = pygame.time.Clock()

# 색상 정의
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# 2. 스프라이트 이미지 불러오기 (크기를 60x60으로 강제 조정)
stone_img = load_sprite("stone", (60, 60))
adventurer_img = load_sprite("adventurer", (60, 60))

# 이미지의 크기(Rect) 정보를 가져와서 위치 설정
# 화면 중앙에 고정된 돌멩이
fixed_rect = stone_img.get_rect(center=(WIDTH // 2, HEIGHT // 2))

# 방향키로 이동할 모험가
moving_rect = adventurer_img.get_rect(topleft=(100, 100))

speed = 5
radius = fixed_rect.width // 2  # 반지름 설정

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 키보드 입력 처리
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        moving_rect.x -= speed
    if keys[pygame.K_RIGHT]:
        moving_rect.x += speed
    if keys[pygame.K_UP]:
        moving_rect.y -= speed
    if keys[pygame.K_DOWN]:
        moving_rect.y += speed

    # 3. 최적화된 원형 충돌 감지 로직
    center1 = fixed_rect.center
    center2 = moving_rect.center
    
    dx = center1[0] - center2[0]
    dy = center1[1] - center2[1]
    
    distance_squared = dx**2 + dy**2
    
    # 충돌 판정
    if distance_squared <= (radius + radius)**2:
        screen.fill(YELLOW)
    else:
        screen.fill(WHITE)

    # 4. 오브젝트 그리기
    # 기존의 draw.rect 대신 blit을 사용하여 이미지를 화면에 그립니다.
    screen.blit(stone_img, fixed_rect)
    screen.blit(adventurer_img, moving_rect)

    # 빨간색 AABB 및 파란색 원형 Bounding Box (시각적 확인용)
    pygame.draw.rect(screen, RED, fixed_rect, 2)
    pygame.draw.rect(screen, RED, moving_rect, 2)
    pygame.draw.circle(screen, BLUE, center1, radius, 2)
    pygame.draw.circle(screen, BLUE, center2, radius, 2)

    # 화면 업데이트
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()