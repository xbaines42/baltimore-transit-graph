from src.transit_graph.graph import Graph


def test_bfs():
    graph = Graph()

    graph.add_edge("A", "B")
    graph.add_edge("B", "C")

    result = graph.bfs("A")

    assert result == ["A", "B", "C"]


def test_dijkstra():
    graph = Graph()

    graph.add_edge("A", "B", 2)
    graph.add_edge("B", "C", 3)
    graph.add_edge("A", "C", 10)

    distance, predecessor = graph.dijkstra("A")

    assert distance["C"] == 5
