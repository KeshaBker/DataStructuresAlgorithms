
from graph import Graph


def test_add_vertex():
    g = Graph()
    g.add_vertex("A")
    assert "A" in g.vertices


def test_add_edge():
    g = Graph()
    g.add_edge("A", "B")
    assert ("A", "B") in g.edges


def test_adjacency_matrix():
    g = Graph()
    g.add_edge("A", "B")

    assert g.adjacency_matrix() == [
        [0, 1],
        [1, 0]
    ]


def test_incidence_matrix():
    g = Graph()
    g.add_edge("A", "B")

    assert g.incidence_matrix() == [
        [1],
        [1]
    ]


def test_adjacency_list():
    g = Graph()
    g.add_edge("A", "B")

    assert g.adjacency_list() == {
        "A": ["B"],
        "B": ["A"]
    }


def test_edge_list():
    g = Graph()
    g.add_edge("A", "B")

    assert g.edge_list() == [("A", "B")]


def test_save_and_load():
    g = Graph()
    g.add_edge("A", "B")
    g.save()

    new_graph = Graph()
    new_graph.load()

    assert new_graph.vertices == g.vertices
    assert new_graph.edges == g.edges


def test_dot():
    g = Graph()
    g.add_edge("A", "B")

    assert g.to_dot() == 'graph G {\n    A -- B;\n}'
