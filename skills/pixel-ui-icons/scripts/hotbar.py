"""Generate a reusable, code-free Godot 4.3+ pixel-art inventory hotbar scene."""

from __future__ import annotations

__all__ = ["scene"]

_MIN_SLOTS = 1
_MAX_SLOTS = 8

_SLOT_SIZE = 72
_ICON_SIZE = 64
_ICON_HALF = _ICON_SIZE // 2
_SLOT_GAP = 4

_DOCK_BORDER_X = 1
_DOCK_BORDER_TOP = 1
_DOCK_BORDER_BOTTOM = 2
_DOCK_MARGIN_X = 2
_DOCK_MARGIN_TOP = 2
_DOCK_MARGIN_BOTTOM = 4

_TRAY_BORDER = 1
_TRAY_MARGIN = 4

_DOCK_CHROME_X = (_DOCK_MARGIN_X + _TRAY_MARGIN) * 2
_DOCK_CHROME_Y = (_DOCK_MARGIN_TOP + _TRAY_MARGIN) + (_DOCK_MARGIN_BOTTOM + _TRAY_MARGIN)

_SUB_RESOURCES: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    (
        "StyleBoxFlat",
        "StyleBoxFlat_dock_frame",
        (
            f"content_margin_left = {float(_DOCK_MARGIN_X)}",
            f"content_margin_top = {float(_DOCK_MARGIN_TOP)}",
            f"content_margin_right = {float(_DOCK_MARGIN_X)}",
            f"content_margin_bottom = {float(_DOCK_MARGIN_BOTTOM)}",
            "bg_color = Color(0.1686, 0.2667, 0.4314, 1)",
            f"border_width_left = {_DOCK_BORDER_X}",
            f"border_width_top = {_DOCK_BORDER_TOP}",
            f"border_width_right = {_DOCK_BORDER_X}",
            f"border_width_bottom = {_DOCK_BORDER_BOTTOM}",
            "border_color = Color(0.0314, 0.0588, 0.1176, 1)",
            "shadow_color = Color(0.0157, 0.0314, 0.0706, 0.6)",
            "shadow_size = 3",
            "shadow_offset = Vector2(0, 2)",
            "anti_aliasing = false",
        ),
    ),
    (
        "StyleBoxFlat",
        "StyleBoxFlat_dock_tray",
        (
            f"content_margin_left = {float(_TRAY_MARGIN)}",
            f"content_margin_top = {float(_TRAY_MARGIN)}",
            f"content_margin_right = {float(_TRAY_MARGIN)}",
            f"content_margin_bottom = {float(_TRAY_MARGIN)}",
            "bg_color = Color(0.0471, 0.0863, 0.1608, 1)",
            f"border_width_left = {_TRAY_BORDER}",
            f"border_width_top = {_TRAY_BORDER}",
            f"border_width_right = {_TRAY_BORDER}",
            f"border_width_bottom = {_TRAY_BORDER}",
            "border_color = Color(0.0275, 0.051, 0.102, 1)",
            "anti_aliasing = false",
        ),
    ),
    (
        "StyleBoxFlat",
        "StyleBoxFlat_slot_normal",
        (
            "bg_color = Color(0.0902, 0.1569, 0.2784, 1)",
            "border_width_left = 2",
            "border_width_top = 2",
            "border_width_right = 2",
            "border_width_bottom = 2",
            "border_color = Color(0.1961, 0.3098, 0.5098, 1)",
            "shadow_color = Color(0.0157, 0.0314, 0.0706, 0.75)",
            "shadow_size = 1",
            "shadow_offset = Vector2(0, 1)",
            "anti_aliasing = false",
        ),
    ),
    (
        "StyleBoxFlat",
        "StyleBoxFlat_slot_hover",
        (
            "bg_color = Color(0.1294, 0.2235, 0.3882, 1)",
            "border_width_left = 2",
            "border_width_top = 2",
            "border_width_right = 2",
            "border_width_bottom = 2",
            "border_color = Color(0.3922, 0.5804, 0.8588, 1)",
            "shadow_color = Color(0.24, 0.48, 0.88, 0.25)",
            "shadow_size = 2",
            "anti_aliasing = false",
        ),
    ),
    (
        "StyleBoxFlat",
        "StyleBoxFlat_slot_pressed",
        (
            "bg_color = Color(0.1647, 0.1647, 0.2392, 1)",
            "border_width_left = 2",
            "border_width_top = 2",
            "border_width_right = 2",
            "border_width_bottom = 2",
            "border_color = Color(0.9412, 0.6392, 0.1412, 1)",
            "shadow_color = Color(0.95, 0.62, 0.12, 0.38)",
            "shadow_size = 2",
            "anti_aliasing = false",
        ),
    ),
    (
        "StyleBoxFlat",
        "StyleBoxFlat_slot_hover_pressed",
        (
            "bg_color = Color(0.2, 0.1961, 0.2784, 1)",
            "border_width_left = 2",
            "border_width_top = 2",
            "border_width_right = 2",
            "border_width_bottom = 2",
            "border_color = Color(1, 0.8157, 0.3294, 1)",
            "shadow_color = Color(1, 0.78, 0.25, 0.45)",
            "shadow_size = 2",
            "anti_aliasing = false",
        ),
    ),
    (
        "StyleBoxFlat",
        "StyleBoxFlat_slot_focus",
        (
            "draw_center = false",
            "border_width_left = 1",
            "border_width_top = 1",
            "border_width_right = 1",
            "border_width_bottom = 1",
            "border_color = Color(1, 0.9451, 0.702, 1)",
            "expand_margin_left = 1.0",
            "expand_margin_top = 1.0",
            "expand_margin_right = 1.0",
            "expand_margin_bottom = 1.0",
            "anti_aliasing = false",
        ),
    ),
    ("ButtonGroup", "ButtonGroup_slots", ()),
)


def _normalize_relative_path(raw: str) -> str:
    if not isinstance(raw, str):
        raise ValueError("each file path must be a str")
    path = raw.strip()
    while path.startswith("./"):
        path = path[2:]
    if not path:
        raise ValueError("file path must not be empty")
    if (
        path.startswith("/")
        or "\\" in path
        or "://" in path
        or any(ord(ch) < 32 for ch in path)
    ):
        raise ValueError(f"expected local POSIX relative path, got: {raw!r}")
    parts = path.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise ValueError(f"invalid relative path segments: {raw!r}")
    return path


def _escape_godot_string(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def scene(files: list[str]) -> str:
    """Return a Godot 4.3+ text scene (.tscn) for a 1-8 slot pixel-art hotbar."""
    if not isinstance(files, list) or not (_MIN_SLOTS <= len(files) <= _MAX_SLOTS):
        raise ValueError(
            f"files must be a list of {_MIN_SLOTS} to {_MAX_SLOTS} relative paths"
        )

    clean_paths = [_normalize_relative_path(item) for item in files]
    slot_count = len(clean_paths)

    ext_id_by_path: dict[str, str] = {}
    ext_entries: list[tuple[str, str]] = []
    for path in clean_paths:
        if path not in ext_id_by_path:
            ext_id = f"{len(ext_entries) + 1}_icon"
            ext_id_by_path[path] = ext_id
            ext_entries.append((ext_id, path))

    load_steps = len(ext_entries) + len(_SUB_RESOURCES) + 1

    dock_width = slot_count * _SLOT_SIZE + (slot_count - 1) * _SLOT_GAP + _DOCK_CHROME_X
    dock_height = _SLOT_SIZE + _DOCK_CHROME_Y
    half_w = dock_width / 2
    half_h = dock_height / 2

    lines: list[str] = [f"[gd_scene load_steps={load_steps} format=3]", ""]

    for ext_id, path in ext_entries:
        escaped = _escape_godot_string(path)
        lines.append(
            f'[ext_resource type="Texture2D" path="{escaped}" id="{ext_id}"]'
        )
    lines.append("")

    for res_type, res_id, props in _SUB_RESOURCES:
        lines.append(f'[sub_resource type="{res_type}" id="{res_id}"]')
        lines.extend(props)
        lines.append("")

    lines.extend(
        [
            '[node name="Hotbar" type="PanelContainer"]',
            "texture_filter = 1",
            "anchors_preset = 8",
            "anchor_left = 0.5",
            "anchor_top = 0.5",
            "anchor_right = 0.5",
            "anchor_bottom = 0.5",
            f"offset_left = {-half_w}",
            f"offset_top = {-half_h}",
            f"offset_right = {half_w}",
            f"offset_bottom = {half_h}",
            "grow_horizontal = 2",
            "grow_vertical = 2",
            "size_flags_horizontal = 4",
            "size_flags_vertical = 4",
            'theme_override_styles/panel = SubResource("StyleBoxFlat_dock_frame")',
            "",
            '[node name="Tray" type="PanelContainer" parent="."]',
            "layout_mode = 2",
            "mouse_filter = 2",
            'theme_override_styles/panel = SubResource("StyleBoxFlat_dock_tray")',
            "",
            '[node name="Slots" type="HBoxContainer" parent="Tray"]',
            "layout_mode = 2",
            "mouse_filter = 2",
            f"theme_override_constants/separation = {_SLOT_GAP}",
            "alignment = 1",
        ]
    )

    for index, path in enumerate(clean_paths):
        slot_name = f"Slot{index + 1}"
        slot_parent_path = f"Tray/Slots/{slot_name}"
        ext_id = ext_id_by_path[path]

        lines.append("")
        lines.append(f'[node name="{slot_name}" type="Button" parent="Tray/Slots"]')
        lines.append(f"custom_minimum_size = Vector2({_SLOT_SIZE}, {_SLOT_SIZE})")
        lines.append("layout_mode = 2")
        lines.append("size_flags_horizontal = 4")
        lines.append("size_flags_vertical = 4")
        if slot_count > 1:
            left_name = f"Slot{((index - 1) % slot_count) + 1}"
            right_name = f"Slot{((index + 1) % slot_count) + 1}"
            lines.append(f'focus_neighbor_left = NodePath("../{left_name}")')
            lines.append(f'focus_neighbor_right = NodePath("../{right_name}")')
        lines.append("mouse_default_cursor_shape = 2")
        lines.append(
            'theme_override_styles/normal = SubResource("StyleBoxFlat_slot_normal")'
        )
        lines.append(
            'theme_override_styles/hover = SubResource("StyleBoxFlat_slot_hover")'
        )
        lines.append(
            'theme_override_styles/pressed = SubResource("StyleBoxFlat_slot_pressed")'
        )
        lines.append(
            'theme_override_styles/hover_pressed = SubResource("StyleBoxFlat_slot_hover_pressed")'
        )
        lines.append(
            'theme_override_styles/disabled = SubResource("StyleBoxFlat_slot_normal")'
        )
        lines.append(
            'theme_override_styles/focus = SubResource("StyleBoxFlat_slot_focus")'
        )
        lines.append("toggle_mode = true")
        if index == 0:
            lines.append("button_pressed = true")
        lines.append('button_group = SubResource("ButtonGroup_slots")')

        lines.extend(
            [
                "",
                f'[node name="TopBevel" type="ColorRect" parent="{slot_parent_path}"]',
                "layout_mode = 1",
                "anchors_preset = 10",
                "anchor_right = 1.0",
                "offset_left = 2.0",
                "offset_top = 2.0",
                "offset_right = -2.0",
                "offset_bottom = 3.0",
                "grow_horizontal = 2",
                "mouse_filter = 2",
                "color = Color(0.8, 0.9, 1, 0.16)",
                "",
                f'[node name="BottomShade" type="ColorRect" parent="{slot_parent_path}"]',
                "layout_mode = 1",
                "anchors_preset = 12",
                "anchor_top = 1.0",
                "anchor_right = 1.0",
                "anchor_bottom = 1.0",
                "offset_left = 2.0",
                "offset_top = -3.0",
                "offset_right = -2.0",
                "offset_bottom = -2.0",
                "grow_horizontal = 2",
                "grow_vertical = 0",
                "mouse_filter = 2",
                "color = Color(0.0157, 0.0314, 0.0706, 0.55)",
                "",
                f'[node name="Icon" type="TextureRect" parent="{slot_parent_path}"]',
                "texture_filter = 1",
                "layout_mode = 1",
                "anchors_preset = 8",
                "anchor_left = 0.5",
                "anchor_top = 0.5",
                "anchor_right = 0.5",
                "anchor_bottom = 0.5",
                f"offset_left = {-float(_ICON_HALF)}",
                f"offset_top = {-float(_ICON_HALF)}",
                f"offset_right = {float(_ICON_HALF)}",
                f"offset_bottom = {float(_ICON_HALF)}",
                "grow_horizontal = 2",
                "grow_vertical = 2",
                "mouse_filter = 2",
                f'texture = ExtResource("{ext_id}")',
                "expand_mode = 1",
                "stretch_mode = 5",
            ]
        )

    lines.append("")
    return "\n".join(lines)
