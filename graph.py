
import json


class Graph:
    def __init__(self):
        self.vertices = []
        self.edges = []

    # Добавление вершины
    def add_vertex(self, vertex):
        if vertex not in self.vertices:
            self.vertices.append(vertex)

    # Добавление ребра
    def add_edge(self, a, b):
        self.add_vertex(a)
        self.add_vertex(b)

        if (a, b) not in self.edges and (b, a) not in self.edges:
            self.edges.append((a, b))

    # Матрица смежности
    def adjacency_matrix(self):
        matrix = []

        for a in self.vertices:
            row = []

            for b in self.vertices:
                if (a, b) in self.edges or (b, a) in self.edges:
                    row.append(1)
                else:
                    row.append(0)

            matrix.append(row)

        return matrix

    # Матрица инцидентности
    def incidence_matrix(self):
        matrix = []

        for vertex in self.vertices:
            row = []

            for edge in self.edges:
                if vertex in edge:
                    row.append(1)
                else:
                    row.append(0)

            matrix.append(row)

        return matrix

    # Список смежности
    def adjacency_list(self):
        result = {}

        for vertex in self.vertices:
            result[vertex] = []

            for a, b in self.edges:
                if vertex == a:
                    result[vertex].append(b)
                elif vertex == b:
                    result[vertex].append(a)

        return result

    # Список рёбер
    def edge_list(self):
        return self.edges

    # Сохранение в файл
    def save(self):
        data = {
            "vertices": self.vertices,
            "edges": self.edges
        }

        with open("graph.json", "w") as file:
            json.dump(data, file)

    # Загрузка из файла
    def load(self):
        with open("graph.json", "r") as file:
            data = json.load(file)

        self.vertices = data["vertices"]
        self.edges = [tuple(edge) for edge in data["edges"]]

    # Преобразование в DOT
    def to_dot(self):
        result = "graph G {\n"

        for a, b in self.edges:
            result += f"    {a} -- {b};\n"

        result += "}"
        return result


# Проверка программы
if __name__ == "__main__":

    g = Graph()

    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")

    print("Матрица смежности:")
    print(g.adjacency_matrix())

    print("\nМатрица инцидентности:")
    print(g.incidence_matrix())

    print("\nСписок смежности:")
    print(g.adjacency_list())

    print("\nСписок рёбер:")
    print(g.edge_list())

    g.save()
    print("\nГраф сохранён!")

    print("\nDOT:")
    print(g.to_dot())
