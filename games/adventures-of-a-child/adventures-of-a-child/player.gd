extends CharacterBody2D

var player_name: String = ""
var selected_character: String = ""
var is_active = true
@onready var jump_sound = $jump
@onready var sprite      = $AnimatedSprite2D
@onready var name_label  = $Label
@onready var hurt_timer  = $HurtTimer
@onready var heart_label = $HeartLabel

var hearts := 5
var score := 0
var is_dead := false

const WALK_SPEED = 150
const GRAVITY = 20
const HIGH_JUMP_FORCE = -540

func _ready():
	add_to_group("Player")

func _physics_process(_delta):
	if is_dead:
		return  # اللاعب مات، ما يتحرك

	# حركة أفقية
	var dir_x = 0
	if Input.is_action_pressed("ui_left"):
		dir_x = -1
	elif Input.is_action_pressed("ui_right"):
		dir_x = 1

	velocity.x = dir_x * WALK_SPEED

	# جاذبية ووضع الأرض
	if not is_on_floor():
		velocity.y += GRAVITY
	else:
		velocity.y = 0

	# قفز
	if Input.is_action_just_pressed("ui_accept") and is_on_floor():
		velocity.y = HIGH_JUMP_FORCE
		jump_sound.play()
		sprite.play(selected_character + "_High_jump")

	# انعكاس الصورة
	if dir_x != 0:
		sprite.flip_h = dir_x < 0
		

	# تشغيل الأنيميشن المناسب عند المشي أو الوقوف
	if is_on_floor():
		if dir_x != 0:
			sprite.play(selected_character + "_walk")
		else:
			sprite.play(selected_character + "_idle")

	move_and_slide()

func set_player_name(name: String) -> void:
	player_name = name
	print("Player name set to:", player_name)

func set_character(character: String) -> void:
	selected_character = character
	print("Selected character:", selected_character)

	# تحميل ملف الأنيميشن المناسب بناءً على اسم الشخصية
	var path = "res://Characters/" + character + "/" + character + ".tres"
	sprite.frames = load(path)
	sprite.play(selected_character + "_idle")

func take_damage(amount):
	if hurt_timer.is_stopped() and not is_dead:
		sprite.play(selected_character + "_hurt")
		hurt_timer.start()

		hearts -= amount
		heart_label.text = "Heart: " + str(hearts)

		if hearts <= 0:
			die()

func die():
	is_dead = true
	sprite.play(selected_character + "_death")
	set_physics_process(false)
	set_process(false)
	await get_tree().create_timer(1.0).timeout
	get_tree().reload_current_scene()
