/** @odoo-module **/

import { registry } from "@web/core/registry";
import { listView } from "@web/views/list/list_view";
import { ListController } from "@web/views/list/list_controller";

class ConsumableManagerListController extends ListController {
    get modelParams() {
        return {
            ...super.modelParams,
            activeIdsLimit: Number.MAX_SAFE_INTEGER,
        };
    }
}

registry.category("views").add("consumable_manager_unlimited_list", {
    ...listView,
    Controller: ConsumableManagerListController,
});
