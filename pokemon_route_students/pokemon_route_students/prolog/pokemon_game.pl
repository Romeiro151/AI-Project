:-ensure_loaded("prolog/pokemon_list.pl").
:-ensure_loaded("prolog/pokemon_info_attacks.pl").
:-ensure_loaded("prolog/pokemon_route.pl").

player_starts(0,0).

% TO DO
next_rooms(Col, Line,Rooms) :-
    RightCol is Col + 1, LeftCol is Line - 1,
    UnderLine is Col + 1, AboveLine is Line + 1,
    Directions = [[RightCol, Line], [LeftCol, Line], [Col, UnderLine], [Col, AboveLine]],
    findNeighbourPokemon(Directions, [], Rooms).

findNeighbourPokemon([], List, List).

findNeighbourPokemon([[PosCol, PosLine] | Tail], List, Rooms) :-
    PosCol >= 0, PosLine >= 0,
    getPokemonAtPosition(PosCol, PosLine, Id, Level),
    pokemon(Id, Name, Types),
    NewNeighbour = [Id, Name, Level, PosCol, PosLine, Types],
    findNeighbourPokemon(Tail, [NewNeighbour | List], Rooms).

findNeighbourPokemon([_|Tail], List, Rooms) :-
    findNeighbourPokemon(Tail, List, Rooms).

getPokemonAtPosition(Col, Line, Id, Level) :-
    route(M),
    searchLine(Line, M, FinalLine),
    searchCol(Col, FinalLine, (Id, Level)).

searchLine([], _, _, []).
searchLine(N, [_|T], Line) :-
    N > 0,
    N1 is N - 1,
    searchLine(N1, T, Line).

percorrer_linha([], _, _, []).

percorrer_linha([(0, _)|Outros], X, Y, Tail):-
    Y1 is Y + 1,
    percorrer_linha(Outros, X, Y1, Tail).

percorrer_linha([(Id, Nivel)|Outros], X, Y, [[Id, Nome, Nivel, X, Y, Tipos] | Tail]) :-
    pokemon(Id, Nome, Tipos),
    Y1 is Y + 1,
    percorrer_linha(Outros, X, Y1, Tail).

searchCol(0, [H|_], H).
searchCol(N, [_|T], Col) :-
    N > 0,
    N1 is N - 1,
    searchCol(N1, T, Col).
