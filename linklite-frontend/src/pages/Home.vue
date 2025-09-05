<template>
	<div class="mt-6">
		<div class="px-3 flex items-center justify-between mb-4">
			<h2 class="text-gray-900 font-semibold">Links</h2>
			<Button @click="dialog1 = true" variant="solid">Create</Button>
		</div>
		<ListView
			v-if="links.list.data"
			class="h-[150px]"
			:columns="[
				{
					label: 'Short Link',
					key: 'name',
					width: 0.3,
				},
				{
					label: 'Destination',
					key: 'destination_url',
				},
				{
					label: 'Description',
					key: 'description',
				},
			]"
			:rows="links.list.data"
			:options="{
				onRowClick: (row) => {
					editDialog = true;
					Object.assign(newLink, row); // ✅
				},
			}"
		/>
		<Dialog
			:options="{
				title: 'New Short Link',
				message: 'Are you sure you want to proceed with this action?',
				size: 'lg',
				icon: {
					name: 'alert-triangle',
					appearance: 'warning',
				},
				actions: [
					{
						label: 'Confirm',
						variant: 'solid',
						onClick: (close) => {
							links.insert.submit(
								{ ...newLink },
								{
									onSuccess: () => {
										newLink.short_link = '';
										newLink.destination_url = '';
										newLink.description = '';
										close(); // ✅ closes the dialog after success
										dialog1.value = false; // extra safety to ensure modal closes
									},
								},
							);
						},
					},
				],
			}"
			v-model="dialog1"
		>
			<template #body-content>
				<FormControl
					:type="'text'"
					variant="subtle"
					placeholder="Destination Url"
					label="Destination Url"
					v-model="newLink.destination_url"
				/>
				<FormControl
					:type="'text'"
					variant="subtle"
					placeholder="Short Link"
					label="Short Link"
					v-model="newLink.short_link"
				/>
				<FormControl
					:type="'textarea'"
					variant="Description"
					placeholder="Description"
					label="Short Link"
					v-model="newLink.description"
				/>
			</template>
			<ErrorMessage class="m-2 red-100" :message="links.insert.message" />
		</Dialog>
		<Dialog
			:options="{
				title: 'Edite Short Link',
				message: 'Are you sure you want to proceed with this action?',
				size: 'lg',
				icon: {
					name: 'alert-triangle',
					appearance: 'warning',
				},
				actions: [
					{
						label: 'Confirm',
						variant: 'solid',
						onClick: (close) => {
							links.setValue.submit(
								{
									description: newLink.description,
									destination_url: newLink.destination_url,
                  name:newLink.name
								},
								{
									onSuccess: () => {
										newLink.short_link = '';
										newLink.destination_url = '';
										newLink.description = '';
										close(); // ✅ closes the dialog after success
										editDialog = false; // extra safety to ensure modal closes
									},
								},
							);
						},
					},
					{
						label: 'Delete',
						variant: 'outline',
						theme: 'red',
						onClick: (close) => {
							console.log('newLink: ', newLink);
							links.delete.submit(newLink.name, {
								onSuccess: () => {
									close(); // ✅ closes the dialog after success
									editDialog.value = false; // extra safety to ensure modal closes
								},
							});
						},
					},
				],
			}"
			v-model="editDialog"
		>
			<template #body-content>
				<FormControl
					:type="'text'"
					variant="subtle"
					placeholder="Destination Url"
					label="Destination Url"
					v-model="newLink.destination_url"
				/>
				<!-- <FormControl
					:type="'text'"
					variant="subtle"
					placeholder="Short Link"
					label="Short Link"
					v-model="newLink.short_link"
				/> -->
				<FormControl
					:type="'textarea'"
					variant="Description"
					placeholder="Description"
					label="Short Link"
					v-model="newLink.description"
				/>
			</template>
			<ErrorMessage class="m-2 red-100" :message="links.insert.message" />
		</Dialog>
	</div>
</template>

<script setup>
import { Dialog, createListResource, createResource, FormControl, ErrorMessage } from "frappe-ui";
import { ref, reactive } from "vue";
import { session } from "../data/session";
import { ListView } from "frappe-ui";
import { onKeyStroke } from "@vueuse/core";

const ping = createResource({
	url: "ping",
	auto: true,
});
const links = createListResource({
	doctype: "Short Link",
	fields: ["name", "destination_url", "description"],
	orderBy: "creation desc",
	auto: true,
});
const newLink = reactive({
	short_link: "",
	destination_url: "",
	description: "",
});
const dialog1 = ref(false);
const editDialog = ref(false);

onKeyStroke(["c", "C"], () => {
	dialog1.value = true;
});
</script>
