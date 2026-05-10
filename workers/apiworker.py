# Nama: [Nama Anda]
# NIM: [NIM Anda]
# Kelas: [Kelas Anda]

from PySide6.QtCore import QObject, Signal
from services.apiservice import ApiService
import requests


class ApiWorker(QObject):

    finished = Signal()
    result = Signal(str, object)
    error = Signal(str)

    def __init__(
        self,
        action,
        post_id=None,
        data=None
    ):
        super().__init__()

        self.action = action
        self.post_id = post_id
        self.data = data

    def run(self):

        try:

            result = None

            if self.action == "GET_ALL":

                result = ApiService.get_all_posts()

            elif self.action == "GET_ONE":

                result = ApiService.get_post(
                    self.post_id
                )

            elif self.action == "CREATE":

                result = ApiService.create_post(
                    self.data
                )

            elif self.action == "UPDATE":

                result = ApiService.update_post(
                    self.post_id,
                    self.data
                )

            elif self.action == "DELETE":

                result = ApiService.delete_post(
                    self.post_id
                )

            self.result.emit(
                self.action,
                result
            )

        except requests.exceptions.Timeout:

            self.error.emit(
                "Request timeout! Periksa koneksi internet."
            )

        except requests.exceptions.ConnectionError:

            self.error.emit(
                "Gagal terhubung ke server."
            )

        except ValueError as e:

            self.error.emit(
                str(e)
            )

        except Exception as e:

            self.error.emit(
                f"Error: {str(e)}"
            )

        finally:

            self.finished.emit()