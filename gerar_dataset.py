import json

pares = [
    (
        "Crie um pulo com coyote time em HTML5 Canvas e JavaScript.",
        "1. Guarde coyoteTimer = 0.12 quando o jogador estiver no chao.\n2. Fora do chao, subtraia dt de coyoteTimer.\n3. Ao apertar Espaco, permita pular se coyoteTimer > 0.\n\n```js\nif (noChao) coyoteTimer = 0.12;\nelse coyoteTimer = Math.max(0, coyoteTimer - dt);\nif (puloPressionado && coyoteTimer > 0) {\n  vy = -420;\n  coyoteTimer = 0;\n}\n```",
    ),
    (
        "Como fazer movimento 2D com aceleracao e atrito no Godot 4 (GDScript)?",
        "1. Leia a direcao com Input.get_vector.\n2. Use move_toward para acelerar quando houver entrada e frear quando soltar.\n\n```gdscript\nextends CharacterBody2D\nconst VEL = 260.0\nconst ACEL = 1400.0\nfunc _physics_process(delta):\n\tvar dir = Input.get_vector(\"ui_left\", \"ui_right\", \"ui_up\", \"ui_down\")\n\tvelocity = velocity.move_toward(dir * VEL, ACEL * delta)\n\tmove_and_slide()\n```",
    ),
    (
        "Como salvar moedas do jogador no Roblox usando DataStoreService em Luau?",
        "1. Crie leaderstats ao entrar.\n2. Carregue e salve usando pcall para evitar perda em falhas de rede.\n\n```lua\nlocal DataStoreService = game:GetService(\"DataStoreService\")\nlocal store = DataStoreService:GetDataStore(\"MoedasV1\")\ngame.Players.PlayerAdded:Connect(function(plr)\n\tlocal stats = Instance.new(\"Folder\", plr)\n\tstats.Name = \"leaderstats\"\n\tlocal moedas = Instance.new(\"IntValue\", stats)\n\tmoedas.Name = \"Moedas\"\n\tlocal ok, val = pcall(function() return store:GetAsync(plr.UserId) end)\n\tif ok and val then moedas.Value = val end\nend)\n```",
    ),
    (
        "Como detectar colisao com trigger na Unity em C#?",
        "1. Marque Is Trigger no Collider.\n2. Implemente OnTriggerEnter comparando a tag.\n\n```csharp\nusing UnityEngine;\npublic class ColetaMoeda : MonoBehaviour {\n    void OnTriggerEnter(Collider other) {\n        if (other.CompareTag(\"Player\")) {\n            Destroy(gameObject);\n        }\n    }\n}\n```",
    ),
    (
        "Como aplicar impulso para cima em um ACharacter na Unreal Engine (C++)?",
        "1. Use LaunchCharacter no ACharacter com Z positivo.\n2. Passe true em bZOverride para zerar queda anterior.\n\n```cpp\nLaunchCharacter(FVector(0.f, 0.f, 600.f), false, true);\n```",
    ),
    (
        "Como checar colisao AABB entre dois retangulos em HTML5 Canvas?",
        "Compare se os limites X e Y dos dois retangulos se sobrepoem ao mesmo tempo.\n\n```js\nfunction colide(a, b) {\n  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;\n}\n```",
    ),
]

with open("exemplos_jogos.jsonl", "w", encoding="utf-8") as f:
    for pergunta, resposta in pares:
        item = {
            "messages": [
                {"role": "user", "content": [{"type": "text", "text": pergunta}]},
                {"role": "assistant", "content": [{"type": "text", "text": resposta}]},
            ]
        }
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Gerados {len(pares)} exemplos em exemplos_jogos.jsonl")
