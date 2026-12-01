
class EntradaIndex:
    def __init__(self, key, referencia):
        self.key = key
        self.referencia = referencia
        self.next = None


class Index:
    def __init__(self, capacidad=101):
        self.capacidad = capacidad
        self.buckets = [None] * capacidad

    def funcion_hash(self, key):
        return hash(key) % self.capacidad

    def insertar(self, key, referencia):
        posicion = self.funcion_hash(key)

        actual = self.buckets[posicion]

        while actual is not None:
            if actual.key == key:
                actual.referencia = referencia
                return

            actual = actual.next

        nueva = EntradaIndex(key, referencia)
        nueva.next = self.buckets[posicion]
        self.buckets[posicion] = nueva

    def buscar(self, key):
        posicion = self.funcion_hash(key)

        actual = self.buckets[posicion]

        while actual is not None:
            if actual.key == key:
                return actual.referencia

            actual = actual.next

        return None

    def eliminar(self, key):
        posicion = self.funcion_hash(key)

        actual = self.buckets[posicion]
        anterior = None

        while actual is not None:
            if actual.key == key:
                if anterior is None:
                    self.buckets[posicion] = actual.next
                else:
                    anterior.next = actual.next

                return True

            anterior = actual
            actual = actual.next

        return False

