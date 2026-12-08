# Without Within 비공식 한글패치 - build.py 로 자동 생성된 파일입니다. 직접 고치지 말고 번역 시트를 수정하세요.

init 999 python:
    config.language = "korean"
    # 메뉴 그림을 바꿨으므로 예전 버튼 조각 캐시(game/cache)를 쓰지 않는다
    config.imagemap_cache = False

init 1:
    screen preferences:

        tag menu

        window:
            style "gm_root"

        add "menu_bg_bw"

        imagemap:

            ground "assets/images/menu/options_ground.png"
            idle "assets/images/menu/options_idle.png"
            hover "assets/images/menu/options_hover.png"
            selected_idle "assets/images/menu/options_selected_idle.png"
            selected_hover "assets/images/menu/options_selected_hover.png"

            hotspot (279,177,300,75) action Preference("display", "window")
            hotspot (279,265,300,75) action Preference("display", "fullscreen")

            hotspot (708,177,300,75) action Preference("skip", "seen")
            hotspot (708,263,300,75) action Preference("skip", "all")

            bar pos (790,550) value Preference("music volume") style "pref_slider"
            bar pos (790,615) value Preference("sound volume") style "pref_slider"

            bar pos (360,550) value Preference("text speed") style "pref_slider"
            bar pos (360,615) value Preference("auto-forward time") style "pref_slider"

            hotspot (450,739,158,63) action Language(None)
            hotspot (639,739,107,63) action Language("chinese_traditional")
            hotspot (777,739,107,63) action Language("chinese_simplified")
            hotspot (915,739,107,63) action Language("korean")

            hotspot (490,857,300,75) action Return()
