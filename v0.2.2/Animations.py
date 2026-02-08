from PyQt5.QtCore import QPropertyAnimation, QRect, QEasingCurve, QParallelAnimationGroup, QSequentialAnimationGroup
from PyQt5.QtWidgets import QGraphicsOpacityEffect, QApplication

# Animación de cierre
def close_with_animation(widget, duration=400, on_finished=None, blink=True):
    """Cierra un QWidget con animación de compresión vertical + desvanecido."""
    if getattr(widget, '_animating_close', False):
        return
    widget._animating_close = True

    geo = widget.geometry()
    center_y = geo.y() + geo.height() // 2

    # --- Animación de tamaño ---
    end_geometry = QRect(geo.x(), center_y, geo.width(), 0)
    anim_geometry = QPropertyAnimation(widget, b"geometry")
    anim_geometry.setDuration(duration)
    anim_geometry.setStartValue(geo)
    anim_geometry.setEndValue(end_geometry)
    anim_geometry.setEasingCurve(QEasingCurve.InOutQuad)

    # --- Animación de opacidad ---
    opacity_effect = QGraphicsOpacityEffect(widget)
    widget.setGraphicsEffect(opacity_effect)

    if blink:
        # Animación de parpadeo (secuencia rápida de opacidad)
        blink_anim = QSequentialAnimationGroup(widget)
        for i in range(4):  # 4 parpadeos
            fade_out = QPropertyAnimation(opacity_effect, b"opacity")
            fade_out.setDuration(duration // 8)
            fade_out.setStartValue(1.0)
            fade_out.setEndValue(0.0)
            fade_in = QPropertyAnimation(opacity_effect, b"opacity")
            fade_in.setDuration(duration // 8)
            fade_in.setStartValue(0.0)
            fade_in.setEndValue(1.0)
            blink_anim.addAnimation(fade_out)
            blink_anim.addAnimation(fade_in)
        # Última desvanecida final
        final_fade = QPropertyAnimation(opacity_effect, b"opacity")
        final_fade.setDuration(duration // 4)
        final_fade.setStartValue(1.0)
        final_fade.setEndValue(0.0)
        blink_anim.addAnimation(final_fade)
        anim_opacity = blink_anim
    else:
        anim_opacity = QPropertyAnimation(opacity_effect, b"opacity")
        anim_opacity.setDuration(duration)
        anim_opacity.setStartValue(1.0)
        anim_opacity.setEndValue(0.0)
        anim_opacity.setEasingCurve(QEasingCurve.InOutQuad)

    # --- Animación combinada ---
    group = QParallelAnimationGroup(widget)
    group.addAnimation(anim_geometry)
    group.addAnimation(anim_opacity)

    def _finished():
        # Cerramos de verdad, sin volver a llamar close_with_animation
        widget.setGraphicsEffect(None)
        widget.hide()
        widget.deleteLater()  # elimina del memory
        if on_finished:
            on_finished()
        # QApplication.quit()  # termina el event loop y el proceso
        group.deleteLater()

    group.finished.connect(_finished)
    widget._animation = group  # mantener referencia
    group.start()


def open_with_animation(widget, duration=400):
    """Abre un QWidget con animación de expansión vertical + aparición."""
    geo = widget.geometry()
    center_y = geo.y() + geo.height() // 2

    # --- Animación de tamaño ---
    start_geometry = QRect(
        geo.x(),
        center_y,          # empieza en el centro
        geo.width(),
        0
    )
    anim_geometry = QPropertyAnimation(widget, b"geometry")
    anim_geometry.setDuration(duration)
    anim_geometry.setStartValue(start_geometry)
    anim_geometry.setEndValue(geo)
    anim_geometry.setEasingCurve(QEasingCurve.OutBack)

    # --- Animación de opacidad ---
    opacity_effect = QGraphicsOpacityEffect(widget)
    widget.setGraphicsEffect(opacity_effect)
    opacity_effect.setOpacity(0.0)

    anim_opacity = QPropertyAnimation(opacity_effect, b"opacity")
    anim_opacity.setDuration(duration)
    anim_opacity.setStartValue(0.0)
    anim_opacity.setEndValue(1.0)

    # --- Animación combinada ---
    group = QParallelAnimationGroup(widget)
    group.addAnimation(anim_geometry)
    group.addAnimation(anim_opacity)

    widget._animation = group
    group.start()
