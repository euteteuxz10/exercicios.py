lista_musica = ["Rap do Broly", "Amor de fim de noite"]
deletar_musica = ""
opcao = 0
while opcao !=2:
  print("qual musica desa ouvir?")
  print(" [1]adicionar musicas")
  print("[2] visualizar musica")
  print("[3]")
  print("[4]")
  print("[5]excluir musica")
  opcao = int(input("escolha uma opcao:"))
  if opcao == 1:
    nova_musica = str(input("nova muisca:"))
    lista_musica.append(nova_musica)
    print("Música ", nova_musica, "adicionada com sucesso!")
  elif opcao == 2:
    print("================")
    x=1
  elif opcao == 2:
    print("================")
    x=1
    for musica in lista_musica:
      print(x, " - ", musica)
      x += 1
      deletar_musica
      lista_musica.pop(deletar_musica-1)
      nova_musica = str(input("nova musica"))
  elif opcao == 5:
    print("saindo")
  else:
    print("opcao invalida")
 

