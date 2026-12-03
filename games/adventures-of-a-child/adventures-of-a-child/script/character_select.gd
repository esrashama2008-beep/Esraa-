extends Control

var selected_character: String = ""
var player_name: String = ""

@onready var rogue_button = $rogue
@onready var mage_button = $mage 
@onready var player_name_input = $LineEdit
@onready var choose_button = $Button3

func _on_rogue_pressed() -> void:
	selected_character = "rogue"
	highlight_selected(rogue_button)

func _on_mage_pressed() -> void:
	selected_character = "mage"
	highlight_selected(mage_button)

func highlight_selected(selected_btn: Button) -> void:
	rogue_button.remove_theme_stylebox_override("normal")
	mage_button.remove_theme_stylebox_override("normal")
	var style = StyleBoxFlat.new()
	style.bg_color = Color(0.5, 1, 0.5)
	selected_btn.add_theme_stylebox_override("normal", style)

func _on_button_3_pressed() -> void:
	if selected_character == "":
		print("الرجاء اختيار شخصية أولاً.")
		return
	var player_name = player_name_input.text
	if player_name == "":
		print("الرجاء إدخال اسم اللاعب.")
		return
	Global.selected_character = selected_character
	Global.player_name = player_name
	get_tree().change_scene_to_file("res://level1.tscn")

func _on_button_4_pressed() -> void:
	if selected_character == "":
		print("الرجاء اختيار شخصية أولاً.")
		return
	var player_name = player_name_input.text
	if player_name == "":
		print("الرجاء إدخال اسم اللاعب.")
		return
	Global.selected_character = selected_character
	Global.player_name = player_name
	get_tree().change_scene_to_file("res://level_2.tscn")
