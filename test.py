
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Scrollable content
content_height = 2000
scroll_y = 0

# Scrollbar
scrollbar_x = 760
scrollbar_y = 50
scrollbar_width = 15
scrollbar_height = 500

track = pygame.Rect(
    scrollbar_x, scrollbar_y,
    scrollbar_width, scrollbar_height
)

thumb_height = max(
    30,
    scrollbar_height * HEIGHT // content_height
)

thumb_y = scrollbar_y

dragging = False
drag_offset = 0

running = True

while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Mouse wheel scrolling
        if event.type == pygame.MOUSEWHEEL:
            scroll_y -= event.y * 30
            scroll_y = max(
                0,
                min(scroll_y, content_height - HEIGHT)
            )

        # # Mouse click
        # if event.type == pygame.MOUSEBUTTONDOWN:
        #     if event.button == 1:
        #         thumb = pygame.Rect(
        #             scrollbar_x, thumb_y,
        #             scrollbar_width, thumb_height
        #         )

        #         if thumb.collidepoint(event.pos):
        #             dragging = True
        #             drag_offset = event.pos[1] - thumb_y

        #         elif track.collidepoint(event.pos):
        #             if event.pos[1] < thumb_y:
        #                 scroll_y -= HEIGHT // 2
        #             else:
        #                 scroll_y += HEIGHT // 2

        #             scroll_y = max(
        #                 0,
        #                 min(scroll_y, content_height - HEIGHT)
        #             )

        # if event.type == pygame.MOUSEBUTTONUP:
        #     if event.button == 1:
        #         dragging = False

        # Drag scrollbar
        if event.type == pygame.MOUSEMOTION and dragging:
            new_thumb_y = event.pos[1] - drag_offset

            new_thumb_y = max(
                scrollbar_y,
                min(
                    new_thumb_y,
                    scrollbar_y + scrollbar_height - thumb_height
                )
            )

            scroll_range = content_height - HEIGHT
            thumb_range = scrollbar_height - thumb_height

            scroll_y = int(
                (new_thumb_y - scrollbar_y)
                / thumb_range * scroll_range
            )

    # Update thumb position
    scroll_range = content_height - HEIGHT
    thumb_range = scrollbar_height - thumb_height

    if scroll_range > 0:
        thumb_y = scrollbar_y + int(
            scroll_y / scroll_range * thumb_range
        )
    else:
        thumb_y = scrollbar_y

    # Draw
    screen.fill((30, 30, 30))

    #Draw scrollable content
    for i in range(50):
        y = i * 40 - scroll_y

        pygame.draw.rect(
            screen,
            (70, 100, 160),
            (50, y, 650, 30)
        )

        font = pygame.font.SysFont(None, 24)
        text = font.render(f"Item {i + 1}", True, (255, 255, 255))
        screen.blit(text, (60, y + 5))

    # Draw scrollbar track
    pygame.draw.rect(screen, (65, 65, 65), track)

    # Draw scrollbar thumb
    thumb = pygame.Rect(
        scrollbar_x, thumb_y,
        scrollbar_width, thumb_height
    )

    pygame.draw.rect(
        screen, (180, 180, 180), thumb,
        border_radius=6
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
