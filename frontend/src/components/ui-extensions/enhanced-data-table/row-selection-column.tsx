"use client";

import { createColumnHelper, type ColumnDef } from "@tanstack/react-table";
import { Checkbox } from "@/components/ui/checkbox";

export function getRowSelectionColumn<TData>(): ColumnDef<TData> {
  const columnHelper = createColumnHelper<TData>();
  return columnHelper.display({
    id: "select",
    header: ({ table }) => (
      <div className="flex items-center_v2 justify-center_v2">
        <Checkbox
          checked={
            table.getIsAllPageRowsSelected() ||
            (table.getIsSomePageRowsSelected() && "indeterminate")
          }
          onCheckedChange={(value) => {
            table.toggleAllRowsSelected(Boolean(value));
          }}
          aria-label="Select all"
        />
      </div>
    ),
    cell: ({ row }) => (
      <div className="flex items-center_v2 justify-center_v2">
        <Checkbox
          checked={row.getIsSelected()}
          onCheckedChange={(value) => {
            row.toggleSelected(Boolean(value));
          }}
        />
      </div>
    ),
  });
}
