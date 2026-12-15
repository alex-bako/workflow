// Title field of one note. `save(text)` returns a promise that rejects when the save fails.
export function createTitle(initial, save) {
  const field = {
    title: initial,
    status: "saved",
    type(text) {
      field.title = text;
      field.status = "unsaved";
    },
    async commit() {
      field.status = "saving";
      await save(field.title);
      field.status = "saved";
    },
  };
  return field;
}
