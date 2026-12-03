extends Control
@onready var click_sound = $ClickSound

func _on_Start_pressed() -> void:
	click_sound.play()
	var new_scene = load("res://Level the game.tscn") as PackedScene
	if new_scene:
		get_tree().change_scene_to_packed(new_scene)
	else:
		print("Error loading the scene!")
		
