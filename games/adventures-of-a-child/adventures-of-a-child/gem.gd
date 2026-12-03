extends Area2D

signal collected

@onready var anim = $Sprite

func _ready():
	connect("body_entered", Callable(self, "_on_body_entered"))
	visible = false
	anim.play("Gem")

func _on_body_entered(body):
	if body.is_in_group("Player"):
		emit_signal("collected")
		
		# تحديد المشهد الحالي (Level1 أو Level2)
		var current_scene = get_tree().current_scene.name
		
		# تحديث حالة جمع الجوهرة بناءً على اسم المشهد
		if current_scene == "Level1":
			get_node("/root/Level1").gem_collected = true
		elif current_scene == "Level2":
			get_node("/root/Level2").gem_collected = true
		
		queue_free()
