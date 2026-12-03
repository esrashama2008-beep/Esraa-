extends CharacterBody2D

@export var speed = 100
@export var detection_range = 200
@export var attack_range = 40
@export var damage = 1
@export var return_threshold = 5
@export var max_chase_distance = 150

@onready var anim        = $AnimatedSprite2D
@onready var attack_area = $AttackArea

var initial_position: Vector2
enum State { IDLE, CHASE, ATTACK, RETURN }
var state = State.IDLE

var health = 3
var attack_cooldown := 1.0     # ثواني بين كل ضربة
var last_attack_time := -1.0

func _ready():
	initial_position = position
	# تأكد إن Area2D يرسل الإشارة
	attack_area.connect("body_entered", Callable(self, "_on_AttackArea_body_entered"))

func _physics_process(_delta):
	var player = get_tree().get_first_node_in_group("Player")
	if not player:
		return

	var dist = position.distance_to(player.position)
	# 1) ضبط اتجاه المنطقة حسب وجه الوحش
	if anim.flip_h:
		attack_area.position.x = -20
	else:
		attack_area.position.x =  20

	# 2) اختيار الحالة
	if dist <= attack_range:
		state = State.ATTACK
	elif dist <= detection_range and position.distance_to(initial_position) <= max_chase_distance:
		state = State.CHASE
	elif position.distance_to(initial_position) > return_threshold:
		state = State.RETURN
	else:
		state = State.IDLE

	# 3) تنفيذ الحركة حسب الحالة
	match state:
		State.IDLE:
			velocity = Vector2.ZERO
			anim.play("idle")
		State.CHASE:
			anim.play("walk")
			var dir = (player.position - position).normalized()
			velocity = Vector2(dir.x * speed, 0)
			anim.flip_h = dir.x < 0
		State.ATTACK:
			velocity = Vector2.ZERO
			if anim.animation != "attack":
				anim.play("attack")
		State.RETURN:
			anim.play("walk")
			var dir_home = (initial_position - position).normalized()
			velocity = Vector2(dir_home.x * speed, 0)
			anim.flip_h = dir_home.x < 0

	move_and_slide()

func _on_AttackArea_body_entered(body):
	# يتأكد إنه اللاعب وضربه وقت الهجمة (attack)
	if body.is_in_group("Player") and state == State.ATTACK:
		var now = Time.get_ticks_msec() / 1000.0
		if now - last_attack_time >= attack_cooldown:
			body.take_damage(damage)
			last_attack_time = now

func take_damage(amount):
	health -= amount
	if health > 0:
		anim.play("hurt")
	else:
		anim.play("death")
		await anim.animation_finished
		queue_free()



func _on_attack_area_body_entered(body: Node2D) -> void:
	if body.is_in_group("Player") and state == State.ATTACK:
		var now = Time.get_ticks_msec() / 1000.0
		if now - last_attack_time >= attack_cooldown:
			body.take_damage(damage)
			last_attack_time = now
